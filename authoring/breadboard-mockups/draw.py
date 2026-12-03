from pathlib import Path

OUT = Path(__file__).parent
PREAMBLE = r"""
\documentclass[multi=circuitikz,border=6pt]{standalone}
\usepackage[T1]{fontenc}
\usepackage{lmodern}
\usepackage[european,RPvoltages]{circuitikz}
\renewcommand{\familydefault}{\sfdefault}
\definecolor{ink}{HTML}{182638}
\definecolor{muted}{HTML}{52647A}
\definecolor{line}{HTML}{C8D1DD}
\definecolor{board}{HTML}{F4F7FB}
\definecolor{power}{HTML}{BE362E}
\definecolor{analog}{HTML}{0055CC}
\definecolor{bridge}{HTML}{7549A4}
\definecolor{component}{HTML}{875313}
\ctikzset{bipoles/length=1.4cm}
\tikzset{
    wire/.style={line width=1.65pt,rounded corners=3pt},
    insulated/.style={preaction={draw=white,line width=4.4pt}},
    hole/.style={draw=line,fill=white,line width=.6pt},
    port/.style={circle,fill=white,draw,inner sep=0pt,minimum size=5.1pt,line width=1.1pt},
    used/.style={circle,fill=black,draw=white,inner sep=0pt,minimum size=4pt,line width=.4pt},
    box/.style={draw=line,fill=blue!6,rounded corners=8pt},
    body/.style={anchor=west,text=ink,inner sep=0pt},
    caption/.style={body,text=muted,font=\small},
}
\begin{document}
"""

COL = dict(zip('ABCDEFGHIJ', (5.5, 6.5, 7.5, 8.5, 9.5, 11.5, 12.5, 13.5, 14.5, 15.5)))
ROW = {10: 6, 15: 4, 17: 3, 20: 2, 25: 0}
PLUS = 16.8
MINUS = 18
ESP = 3.2
pages = []


def point(name):
    if isinstance(name, tuple):
        return name
    return COL[name[0]], ROW[int(name[1:])]


def coord(name):
    x, y = point(name)
    return f'({x},{y})'


class Drawing:
    def __init__(self, session, page, title, *, width=19, bottom=-4.15):
        self.body = [
            r'\begin{circuitikz}[scale=.8,transform shape]',
            rf'\path[use as bounding box] (-.15,{bottom}) rectangle ({width},10.05);',
        ]
        self.ports = {}
        self.text((0, 9.82), f'SESSION {session}  /  PAGE {page}', r'caption,font=\small\bfseries')
        self.text((0, 9.15), title, r'body,font=\LARGE\bfseries')
        self.session = session
        self.page = page

    def add(self, line):
        self.body.append(line)

    def text(self, where, label, style='body'):
        self.add(rf'\node[{style}] at {coord(where)} {{{label}}};')

    def line(self, spots, style):
        path = ' -- '.join(coord(spot) for spot in spots)
        self.add(rf'\draw[{style}] {path};')

    def box(self, start, end, style):
        self.add(rf'\draw[{style}] {coord(start)} rectangle {coord(end)};')

    def port(self, where, color):
        position = point(where)
        self.ports[position] = color

    def wire(self, spots, color, *, insulated=False, dashed=False, ends=True):
        style = f'wire,draw={color}'
        if insulated:
            style += ',insulated'
        if dashed:
            style += ',densely dashed'
        self.line(spots, style)
        if ends:
            for endpoint in (spots[0], spots[-1]):
                self.port(endpoint, color)

    def part(self, start, end, symbol, options=''):
        self.add(rf'\draw[component,thick] {coord(start)} to[{symbol}{options}] {coord(end)};')
        self.port(start, 'component')
        self.port(end, 'component')

    def note(self, x, key, value, color='component', y=-2.95):
        self.text((x, y), key, rf'body,text={color},font=\bfseries')
        self.text((x, y-.53), value)

    def breadboard(self, *, extra_row=False):
        self.box((4.25,-1.42), (18.65,7.53), 'draw=line,fill=board,rounded corners=8pt')
        self.box((5.15,-.32), (9.88,6.43), 'draw=none,fill=blue!2')
        self.box((11.12,-.32), (15.83,6.43), 'draw=none,fill=blue!2')
        self.box((10.00,-.37), (11.00,6.43), 'draw=none,fill=black!6,rounded corners=3pt')
        self.text((10.50,7.26), 'centre gap', 'caption,anchor=center')
        for letter, x in COL.items():
            self.text((x,6.78), letter, r'body,anchor=center,font=\bfseries')
        self.text((16.43,7.26), '$+$', r'body,text=power,font=\bfseries')
        self.text((18,7.26), '$-$', r'body,anchor=center,font=\bfseries')

        for row, y in ROW.items():
            if row == 17 and not extra_row:
                continue
            self.text((4.96,y), f'{row}', r'body,anchor=east,font=\bfseries')
            self.line([(5.5,y),(9.5,y)], 'line,line width=1pt')
            self.line([(11.5,y),(15.5,y)], 'line,line width=1pt')
            for x in COL.values():
                self.add(rf'\filldraw[hole] ({x},{y}) circle (.075);')
        for rail, color in [(PLUS,'power!50'),(MINUS,'ink!52')]:
            self.line([(rail,-1),(rail,7)], f'{color},line width=1pt')
            for y in range(-1,8):
                self.add(rf'\filldraw[hole] ({rail},{y}) circle (.075);')

    def esp32(self, signals=()):
        self.box((0,1.05), (ESP,6.85), 'box')
        self.text((.36,6.33), 'ESP32', r'body,font=\large\bfseries')
        self.line([(.36,5.88),(2.83,5.88)], 'line')
        self.text((.36,5.40), '3V3', 'body,text=power')
        for y, label, color in signals:
            self.text((.36,y), label, f'body,text={color}')
        self.text((.36,1.81), 'GND')
        self.text((.36,1.38), 'M--F jumpers', 'caption')
        self.wire([(ESP,5.40),(3.58,5.40),(3.58,8.10),(PLUS,8.10),(PLUS,7)],'power')
        self.wire([(ESP,1.81),(3.54,1.81),(3.54,-2.05),(MINUS,-2.05),(MINUS,-1)],'ink')

    def high(self, hole):
        x, y = point(hole)
        self.wire([hole,(x,y+.32),(PLUS,y+.32),(PLUS,y)], 'power', insulated=True)

    def ret(self, hole, *, rail_y=None, below=.44, dashed=False):
        x, y = point(hole)
        end_y = y if rail_y is None else rail_y
        self.wire([hole,(x,y-below),(MINUS,y-below),(MINUS,end_y)],
                  'ink', insulated=True, dashed=dashed)

    def left_signal(self, y, hole, color='analog', *, lane=3.82, via=None):
        x, dest_y = point(hole)
        via = dest_y + .35 if via is None else via
        self.wire([(ESP,y),(lane,y),(lane,via),(x,via),hole],color,insulated=True)

    def right_signal(self, y, hole, color='bridge', *, lane=3.91, via=None):
        self.left_signal(y,hole,color,lane=lane,via=via)

    def end(self):
        for endpoint,color in self.ports.items():
            self.add(rf'\node[port,draw={color}] at {coord(endpoint)} {{}};')
        self.add(r'\end{circuitikz}')
        pages.append(self)


def bench(session, page, show_signal):
    d = Drawing(session,page,'Power the breadboard rails')
    d.breadboard()
    d.esp32([(3.92,'GPIO23','analog')] if show_signal else [])
    if show_signal:
        d.left_signal(3.92,'B10')
        d.note(12,'Example signal jumper','GPIO23 → B10','analog')
    d.note(0,'Positive rail','ESP32 3V3 → $+$','power')
    d.note(6,'Return rail','ESP32 GND → $-$','ink')
    d.end()


def strips(page):
    title = 'Check continuity with the power disconnected'
    if page == 94:
        title = 'Troubleshoot a breadboard strip'
    d = Drawing(1,page,title,bottom=-.2)
    d.box((.16,2.52),(18.74,7.85),'draw=line,fill=board,rounded corners=8pt')
    left = [1.50,3.00,4.50,6.00,7.50]
    right = [11.25,12.75,14.25,15.75,17.25]
    d.box((8.45,3.55),(10.32,7.00),'draw=none,fill=black!6,rounded corners=3pt')
    d.text((9.38,6.53),'centre gap','caption,anchor=center')
    for slots, letters in [(left,'ABCDE'),(right,'FGHIJ')]:
        d.line([(slots[0],5.05),(slots[-1],5.05)],'line,line width=2pt')
        for x, letter in zip(slots,letters):
            d.text((x,6.00),letter,r'body,anchor=center,font=\bfseries')
            d.add(rf'\filldraw[hole] ({x},5.05) circle (.12);')
    d.wire([(1.50,5.05),(1.50,4.08),(2.05,4.08)],'power',ends=False)
    d.wire([(3.00,5.05),(3.00,4.08),(3.55,4.08)],'ink',ends=False)
    d.port((1.50,5.05),'power')
    d.port((3.00,5.05),'ink')
    d.text((.83,3.55),'Red probe','body,text=power')
    d.text((3.20,3.55),'Black probe','body')
    d.note(.16,'Same strip','Any two holes on A--E should beep.','ink',y=1.47)
    d.note(9.20,'Across the gap','A--E and F--J should have no continuity.','ink',y=1.47)
    d.end()


def led_branch(d, *, for_button=False):
    d.left_signal(4.56 if for_button else 4.1,'B10')
    d.part('E10','E15','R')
    d.part('D15','D20','leD')
    d.ret('E20',rail_y=1 if for_button else None,below=.65 if for_button else .44)


def led(page,title, probes=False):
    d=Drawing(1,page,title)
    d.breadboard()
    d.esp32([(4.10,'GPIO23','analog')])
    led_branch(d)
    if probes:
        d.wire(['C10',(7.5,6.45),(7.98,6.45),(7.98,7.31)],'power',insulated=True,dashed=True,ends=False)
        d.port('C10','power')
        d.text((7.73,7.31),'Red probe','body,text=power,anchor=east')
        d.wire(['C15',(7.5,3.68),(7.0,3.68),(7.0,2.77)],'ink',insulated=True,dashed=True,ends=False)
        d.port('C15','ink')
        d.text((6.72,2.76),'Black probe','body,anchor=east')
        d.note(11.45,'Meter position shown','Across the resistor (DC volts)','ink')
    if page == 54:
        d.note(11.45,'Meter across the resistor','Red on row 10 · black on row 15','ink')
    d.note(0,'330 $\\Omega$','E10 to E15')
    d.note(5.2,'LED polarity','Anode D15 · cathode D20')
    d.end()


def resistor_divider():
    d=Drawing(1,55,'Build a two-resistor voltage divider')
    d.breadboard()
    d.esp32([(3.78,'GPIO34','analog')])
    d.left_signal(3.78,'B15',via=3.62)
    d.high('B10')
    d.part('E10','E15','R')
    d.part('D15','D20','R')
    d.ret('E20')
    d.note(0,'$R_1$ · 10 k$\\Omega$','E10 to E15')
    d.note(6,'$R_2$ · 10 k$\\Omega$','D15 to D20')
    d.note(12,'ADC tap','GPIO34 → B15','analog')
    d.end()


def rc():
    d=Drawing(1,60,'Charge and discharge a capacitor')
    d.breadboard()
    d.esp32([(4.62,'GPIO18','bridge'),(3.42,'GPIO34','analog')])
    d.left_signal(4.62,'B10','bridge')
    d.left_signal(3.42,'B15',via=3.59)
    d.part('E10','E15','R')
    d.part('D15','D20','C')
    d.text((8.88,3.62),'$+$','body,text=component')
    d.text((8.88,2.38),'$-$','body,text=component')
    d.ret('E20')
    d.note(0,'10 k$\\Omega$','Rows 10 and 15 A--E')
    d.note(6,'100 $\\mu$F · polarized','Positive D15 · stripe ($-$) D20')
    d.note(12.4,'Drive and measure','GPIO18: B10 · GPIO34: B15','analog')
    d.end()


def button(page, title, pull=False, heartbeat=False):
    d=Drawing(1,page,title)
    d.breadboard(extra_row=True)
    signals=[(3.46,'GPIO32','bridge')]
    if heartbeat:
        signals.insert(0,(4.56,'GPIO23','analog'))
    d.esp32(signals)
    d.right_signal(3.46,'F15',via=3.73)
    if heartbeat:
        led_branch(d,for_button=True)
    d.box((14.18,3.23),(14.82,3.77),'draw=component,fill=orange!14,rounded corners=2pt')
    d.line(['I15',(14.5,3.77)],'component,thick')
    d.line([(14.5,3.23),'I17'],'component,thick')
    d.port('I15','component')
    d.port('I17','component')
    d.ret('J17',below=.24)
    if pull:
        # The jumper and resistor share the strip through separate holes.
        d.high('I10')
        d.part('J10','J15','R')
    d.note(0,'Momentary button','I15 signal · I17 return')
    if pull:
        d.note(6,'Pull-up · 10 k$\\Omega$','J10 to J15')
    else:
        d.note(6,'No external pull-up','GPIO32 floats with the button open.','bridge')
    if heartbeat:
        d.note(12,'Heartbeat · 330 $\\Omega$','LED anode D15 · cathode D20')
    d.end()


def ldr():
    d=Drawing(2,41,'Light divider on the breadboard')
    d.breadboard()
    d.esp32([(3.72,'GPIO34','analog')])
    d.high('A10')
    d.ret('H20')
    d.wire([(ESP,3.72),(3.88,3.72),(3.88,-1.73),(14.92,-1.73),
            (14.92,3.63),(14.5,3.63),'I15'],'analog',insulated=True)
    d.wire(['E15','F15'],'bridge')
    d.part('D10','D15','photoresistor')
    d.part('G15','G20','R')
    d.part('J15','J20','C')
    d.note(0,'5516 LDR','D10 to D15')
    d.note(4.7,'Removable tap jumper','E15 to F15','bridge')
    d.note(10.2,'10 k$\\Omega$','G15 to G20')
    d.note(14.55,'100 nF','J15 to J20')
    d.text((0,-3.92),'LDR alternatives: 5506 or 5528. Keep the 10 k$\\Omega$ fixed resistor.','caption')
    d.end()


def trimmer():
    d=Drawing(2,45,'Wire a trimmer voltage reference',width=25.3)
    d.breadboard()
    d.esp32([(3.75,'GPIO34','analog')])
    d.high('A10')
    d.ret('G15',rail_y=3,below=.43)
    d.left_signal(3.75,'B15',via=3.64)
    d.box((20,1.0),(25.05,7.65),'box')
    d.text((20.42,7.08),'10 k$\\Omega$ trimmer',r'body,font=\large\bfseries')
    for y, name, color in [(5.9,'Pin 1','power'),(4.55,'Wiper','analog'),(2.42,'Pin 3','ink')]:
        d.text((20.41,y),name,f'body,text={color}')
    d.add(r'\draw[component,thick] (23.7,5.9) to[R] (23.7,2.42);')
    d.line([(22.04,5.9),(23.7,5.9)],'draw=power,thick')
    d.line([(22.04,2.42),(23.7,2.42)],'ink,thick')
    d.add(r'\draw[analog,thick,-stealth] (22.04,4.55) -- (22.58,4.55) -- (22.58,4.16) -- (23.47,4.16);')
    d.wire(['D10',(8.5,6.20),(8.93,6.20),(8.93,7.64),(19.18,7.64),(19.18,5.9),(20,5.9)],'power',insulated=True)
    d.wire(['D15',(8.5,4.34),(19.58,4.34),(19.58,4.55),(20,4.55)],'analog',insulated=True)
    d.wire(['J15',(15.5,3.20),(19.29,3.20),(19.29,2.42),(20,2.42)],'ink',insulated=True)
    d.text((20.42,1.52),'Each pin uses its own spare strip.','caption')
    d.note(0,'Pin 1 → D10','A10 to $+$ supplies the strip.','power')
    d.note(8.42,'Wiper → D15','GPIO34 reads the strip at B15.','analog')
    d.note(16.9,'Pin 3 → J15','G15 to $-$ returns the strip.','ink')
    d.end()


def dac_led():
    d=Drawing(2,49,'Brighten and darken an LED with the DAC')
    d.breadboard()
    d.esp32([(3.80,'GPIO25','analog')])
    d.left_signal(3.80,'A25',via=.34)
    d.part('C20','C25','R')
    # LED leg coordinates are fixed by the exercise, one on each side of the gap.
    d.part('E20','F25','leD')
    d.ret('H25',dashed=True,below=.48,rail_y=0)
    d.note(0,'1 k$\\Omega$','C25 to C20')
    d.note(5.6,'Red LED','Anode E20 · cathode F25')
    d.note(11.0,'Return jumper','Open reading: omit H25 → $-$.','ink')
    d.text((0,-3.92),'Keep the light divider wired. Use 330 $\\Omega$ only if the instructor has verified that load.','caption')
    d.end()


def selftest():
    d=Drawing(2,51,'DAC self-test with a meter tap',width=25.5)
    d.breadboard()
    d.esp32([(4.7,'GPIO25 · DAC','analog'),(3.40,'GPIO34 · ADC','bridge')])
    d.left_signal(4.7,'A25',via=.72)
    d.left_signal(3.4,'B25',lane=3.98,via=.36,color='bridge')
    d.box((20.1,.78),(25.03,5.05),'box')
    d.text((20.52,4.45),'Multimeter',r'body,font=\large\bfseries')
    d.text((20.52,3.8),'DC volts','caption')
    d.text((20.52,2.78),'Red · V','body,text=power')
    d.text((20.52,1.65),'Black · COM')
    d.wire(['C25',(7.5,-.49),(19.35,-.49),(19.35,2.78),(20.1,2.78)],'power',dashed=True,insulated=True)
    d.wire([(MINUS,1),(19.75,1),(19.75,1.65),(20.1,1.65)],'ink',dashed=True,insulated=True)
    d.note(0,'DAC output','GPIO25 → A25','analog')
    d.note(6.7,'ADC input','GPIO34 → B25','bridge')
    d.note(13.45,'Meter probes','Red at C25 · black at $-$','ink')
    d.text((0,-3.92),'Remove the GPIO34 lead from I15 first. The 10 k$\\Omega$ resistor and 100 nF capacitor stay on the divider side.','caption')
    d.end()


def i2c():
    d=Drawing(2,56,'GY-302 on two separate I2C strips',width=29.3,bottom=-4.65)
    d.breadboard()
    d.esp32([(4.62,'GPIO21 · SDA','analog'),(3.48,'GPIO22 · SCL','bridge')])
    d.left_signal(4.62,'B25',via=.71)
    d.right_signal(3.48,'G25',lane=4.09,via=.34)
    left=22
    d.box((left,-.12),(28.89,7.57),'box')
    d.text((22.44,7.05),'GY-302 / BH1750',r'body,font=\large\bfseries')
    ports = [(6,'VCC','power'),(4.89,'SDA','analog'),(3.73,'SCL','bridge'),
             (2,'ADDR','ink'),(1,'GND','ink')]
    for y,name,color in ports:
        d.text((22.44,y),name,f'body,text={color}')
    d.text((24.25,2),r'LOW $\rightarrow$ \texttt{0x23}','caption')
    d.wire([(PLUS,6),(left,6)],'power',insulated=True)
    d.wire(['A25',(5.5,-.49),(19.46,-.49),(19.46,4.89),(left,4.89)],'analog',insulated=True)
    d.wire(['F25',(11.5,-1.29),(20.12,-1.29),(20.12,3.73),(left,3.73)],'bridge',insulated=True)
    d.wire([(MINUS,2),(left,2)],'ink',insulated=True)
    d.wire([(MINUS,1),(left,1)],'ink',insulated=True)
    d.note(0,'SDA · A--E on row 25','Module to A25 · GPIO21 to B25','analog')
    d.note(9.3,'SCL · F--J on row 25','Module to F25 · GPIO22 to G25','bridge')
    d.box((21,-4.27),(28.89,-.64),'draw=line,fill=board,rounded corners=8pt')
    d.text((21.35,-1.08),'Fit only if the module lacks pull-ups',r'body,font=\bfseries')
    d.line([(22.0,-2.05),(25.75,-2.05)],'draw=power,thick')
    d.line([(23.9,-1.64),(23.9,-2.05)],'draw=power,thick')
    d.text((24.06,-1.63),'$+$','body,text=power')
    d.add(r'\node[circ] at (23.9,-2.05) {};')
    for x,label in [(22.0,'C25'),(25.75,'H25')]:
        d.add(rf'\draw[component,thick] ({x},-2.05) to[R] ({x},-3.63);')
        d.port((x,-3.63),'component')
        d.text((x+.41,-2.84),'4.7 k$\Omega$','body,text=component')
        d.text((x,-3.93),label,'body,anchor=center')
    d.end()


def spi():
    d=Drawing(2,67,'RC522 supply rails and SPI leads',width=29.3)
    d.breadboard()
    d.esp32()
    d.box((20.0,.22),(29.03,7.53),'box')
    d.text((20.4,6.99),'RC522',r'body,font=\large\bfseries')
    d.text((20.4,6.36),'3.3 V only','caption')
    d.text((20.4,5.72),'3.3V','body,text=power')
    d.text((20.4,.74),'GND')
    d.wire([(PLUS,5),(19.5,5),(19.5,5.72),(20,5.72)],'power',insulated=True)
    d.wire([(MINUS,1),(19.1,1),(19.1,.74),(20,.74)],'ink',insulated=True)
    d.text((20.4,5.13),'ESP32',r'caption,font=\small\bfseries')
    d.text((26.68,5.13),'RC522 pin',r'caption,font=\small\bfseries')
    routes=[(4.56,'GPIO18','SCK','ink'),(3.84,'GPIO19','MISO','bridge'),
            (3.12,'GPIO23','MOSI','analog'),(2.4,'GPIO5','SDA (CS)','bridge'),
            (1.68,'GPIO27','RST','ink')]
    for y,a,b,color in routes:
        d.text((20.4,y),a)
        d.wire([(23.05,y),(26.42,y)],color)
        d.text((26.68,y),b)
    d.note(0,'Power through the rails','Two M--F leads to the RC522.','power')
    d.note(9.25,'SPI signals go directly to the reader','Five F--F leads. RC522 SDA is chip select.','bridge')
    d.end()


def uart():
    d=Drawing(2,73,'UART source: GT-U7 or one-board loopback',width=29.5)
    d.breadboard()
    d.esp32([(4.7,'GPIO25 · TX','analog'),(3.40,'GPIO26 · RX','bridge')])
    d.left_signal(4.7,'A25',via=.71)
    d.left_signal(3.4,'B25',lane=3.98,via=.34,color='bridge')
    d.text((4.92,1.18),'Loopback · row 25 links TX to RX',r'body,text=muted,font=\bfseries')
    d.box((20,.30),(29.2,7.53),'box')
    d.text((20.41,6.95),'GT-U7 · alternative to loopback',r'body,font=\large\bfseries')
    d.text((20.41,6.24),'Connect the antenna. Leave RXD open.','caption')
    routes=[(5.13,'GT-U7 VCC','Breadboard $+$ (3V3)','power'),
            (4.11,'GT-U7 GND','Breadboard $-$','ink'),
            (3.09,'GT-U7 TXD','ESP32 GPIO26 (RX)','bridge')]
    for y,a,b,color in routes:
        d.text((20.41,y),a,f'body,text={color}')
        d.wire([(23.19,y),(24.65,y)],color)
        d.text((24.94,y),b)
    d.text((20.41,1.72),'GT-U7 logic: 3.3 V (instructor checks).','caption')
    d.text((20.41,1.17),'Power: M--F · TXD: F--F','caption')
    d.note(0,'Loopback TX','GPIO25 → A25','analog')
    d.note(6.55,'Loopback RX','GPIO26 → B25','bridge')
    d.note(13.1,'Choose one route','Disconnect GT-U7 before wiring loopback.','ink')
    d.end()


bench(1,42,True)
strips(43)
led(52,'Wire a resistor and LED in series')
led(53,'Measure the LED circuit',probes=True)
led(54,'Compare the meter reading with a blinking LED')
resistor_divider()
rc()
button(69,'Read a floating button input')
button(71,'Give the button an external pull-up',pull=True)
button(74,'Keep the pull-up and add a heartbeat LED',pull=True,heartbeat=True)
strips(94)
bench(2,39,False)
ldr()
trimmer()
dac_led()
selftest()
i2c()
spi()
uart()

assert len(pages)==19
(OUT/'mockups.tex').write_text(PREAMBLE + '\n'.join('\n'.join(d.body) for d in pages) + '\n\\end{document}\n')
(OUT/'pages.tsv').write_text('\n'.join(f'{d.session}\t{d.page}' for d in pages)+'\n')
