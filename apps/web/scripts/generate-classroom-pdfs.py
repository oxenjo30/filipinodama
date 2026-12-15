"""Generate A4 classroom handouts. Update classroomResources.ts version when PDF bytes change."""
from pathlib import Path
import xml.etree.ElementTree as ET

from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfgen import canvas
from reportlab.platypus import Paragraph

WEB = Path(__file__).resolve().parents[1]
ASSET = WEB / "public/assets/learn/dama-board-numbering.svg"
OUT = WEB / "public/downloads"
W, H = A4
M = 43
INK = colors.HexColor("#252936")
MUTED = colors.HexColor("#596070")
PURPLE = colors.HexColor("#41325a")
GOLD = colors.HexColor("#a77a25")
BLUE = colors.HexColor("#203d6a")
RED = colors.HexColor("#812d38")
BODY = ParagraphStyle("body", fontName="Helvetica", fontSize=10.1, leading=14.1, textColor=INK, alignment=TA_LEFT, spaceAfter=0)
SMALL = ParagraphStyle("small", parent=BODY, fontSize=9, leading=12.5)


def para(c, text, x, top, width, style=BODY):
    p = Paragraph(text, style)
    _, height = p.wrap(width, 1000)
    assert top - height >= 50, "Paragraph would collide with the footer"
    p.drawOn(c, x, top - height)
    return top - height


def header(c, eyebrow, title, subtitle):
    c.setFillColor(PURPLE); c.setFont("Helvetica-Bold", 9)
    c.drawString(M, H-43, eyebrow.upper())
    c.setFillColor(GOLD); c.rect(M, H-55, 42, 3, fill=1, stroke=0)
    c.setFillColor(INK); c.setFont("Helvetica-Bold", 23)
    c.drawString(M, H-84, title)
    para(c, subtitle, M, H-97, W-2*M, SMALL)


def footer(c, label, page):
    c.setStrokeColor(colors.HexColor("#d9d8d2")); c.line(M, 38, W-M, 38)
    c.setFont("Helvetica", 8); c.setFillColor(MUTED)
    c.drawString(M, 25, "FILIPINODAMA.COM  /  CLASSROOM RESOURCES")
    c.drawRightString(W-M, 25, f"{label}  |  {page}")


def heading(c, title, x, y):
    c.setFillColor(PURPLE); c.setFont("Helvetica-Bold", 12)
    c.drawString(x, y, title)
    return y-9


def board(c, x, y, size, pieces, worksheet=False):
    """Read the canonical SVG's numbered square coordinates and draw a print-safe board."""
    root = ET.parse(ASSET).getroot()
    ns = {"s": "http://www.w3.org/2000/svg"}
    labels = root.findall(".//s:text", ns)
    squares = {int(t.text): (float(t.get("x")) / 80 - .5, float(t.get("y")) / 80 - .5) for t in labels}
    assert list(squares) == list(range(1, 33))
    unit = size/8
    c.setFillColor(colors.HexColor("#f4f2eb")); c.rect(x, y, size, size, fill=1, stroke=0)
    for n, (col, row) in squares.items():
        sx, sy = x + col*unit, y + (7-row)*unit
        c.setFillColor(colors.HexColor("#d5d6d5" if worksheet else "#353b46")); c.rect(sx, sy, unit, unit, fill=1, stroke=0)
        if n in pieces:
            side = pieces[n]
            c.setFillColor(BLUE if side == "blue" else RED)
            c.setStrokeColor(colors.white); c.setLineWidth(.8)
            c.circle(sx+unit/2, sy+unit/2, unit*.39, fill=1, stroke=1)
            # Blue gets an extra inner ring, so sides remain distinct in grayscale.
            if side == "blue":
                c.circle(sx+unit/2, sy+unit/2, unit*.32, fill=0, stroke=1)
        c.setFillColor(INK if worksheet and n not in pieces else colors.white); c.setFont("Helvetica-Bold", max(7, unit*.30))
        c.drawCentredString(sx+unit/2, sy+unit*.39, str(n))
    c.setStrokeColor(colors.HexColor("#777777")); c.rect(x, y, size, size, fill=0, stroke=1)


def writing(c, x, y, width, count=1):
    assert y-(count-1)*19 >= 50, "Writing line would collide with the footer"
    c.setStrokeColor(colors.HexColor("#b5b7bb")); c.setLineWidth(.6)
    for i in range(count):
        c.line(x, y-i*19, x+width, y-i*19)


def guide():
    c = canvas.Canvas(str(OUT / "dama-rules-classroom-guide.pdf"), pagesize=A4)
    c.setTitle("Filipino Dama classroom rules guide")
    c.setAuthor("FilipinoDama.com")
    header(c, "Teacher and student reference", "Filipino Dama", "A classroom guide to the default rules used on FilipinoDama Royal.")
    board(c, M, 430, 258, {**{i:"blue" for i in range(1,13)}, **{i:"red" for i in range(21,33)}})
    x = M+278; width = W-M-x
    y = heading(c, "1  Set up", x, 688)
    y = para(c, "Use an 8&#215;8 board and 12 pieces per player. Place pieces on the dark squares of the three nearest rows. The middle two rows are empty.", x, y, width)-15
    y = para(c, "<b>Red starts at the bottom and moves first.</b> Blue starts at the top. Players alternate turns.", x, y, width)-15
    y = para(c, "Numbers identify the 32 playable squares, from 1 at the top to 32 at the bottom. Blue has a double ring and red has one.", x, y, width, SMALL)-18
    y = para(c, "<b>Setup check:</b> Use 24 counters or bottle caps. The bottom-left corner is dark. Count 12 pieces per side.", x, y, width, SMALL)-15
    para(c, "<b>Try it:</b> From this starting position, red can move 21-17.", x, y, width, SMALL)
    para(c, "<b>Starting position.</b> Red moves upward. Only the dark squares are used.", M, 418, 258, SMALL)
    y = heading(c, "2  Move and capture", M, 368)
    y = para(c, "A <b>man</b> is an ordinary uncrowned piece. When no capture is available, it moves one square diagonally forward onto an empty square. To capture, jump over a diagonally adjacent opposing piece into the empty square immediately beyond. Captures may go forward <b>or backward</b>.", M, y, W-2*M)-14
    y = para(c, "<b>Capturing is mandatory.</b> Continue jumping with the same piece while possible, except when it reaches the far row and is crowned. If choices exist, choose a complete line that captures the most pieces. If two sequences tie for the most pieces, choose either.", M, y, W-2*M)-14
    y = para(c, "Jumped pieces remain on the board as blockers until the chain ends and cannot be jumped twice.", M, y, W-2*M)-16
    c.setFillColor(colors.HexColor("#faf5e9")); c.rect(M, y-79, W-2*M, 79, fill=1, stroke=0)
    c.setFillColor(GOLD); c.rect(M, y-79, 4, 79, fill=1, stroke=0)
    example_y = heading(c, "Worked example  /  backward capture", M+14, y-18)
    example_y = para(c, "Only a red man on 10 and a blue man on 15 remain. With 19 empty, red must jump backward: <b>10 x 19</b> captures 15.", M+14, example_y, W-2*M-28, SMALL)-5
    para(c, "<b>Notation:</b> 21-17 means move from 21 to 17. In 10 x 19, x means capture.", M+14, example_y, W-2*M-28, SMALL)
    footer(c, "RULES GUIDE", 1); c.showPage()
    header(c, "Rules guide / continued", "Crowning and winning", "Use this page alongside the numbered starting board.")
    y = heading(c, "3  The flying dama", M, H-145)
    y = para(c, "A man reaching the opponent's back row becomes a dama (king). <b>If it reaches that row during a capture, the chain ends.</b> On a later turn it moves as a king.", M, y, W-2*M)-13
    y = para(c, "A flying king slides any distance along an open diagonal in either direction. It can jump one enemy from a distance and land on any empty square beyond it. It cannot pass over its own piece or two pieces in a row.", M, y, W-2*M)-24
    y = heading(c, "4  Win or draw", M, y)
    y = para(c, "Win by capturing all opposing pieces or leaving the opponent with no legal move. A draw occurs if the same position with the same side to move appears three times.", M, y, W-2*M)-13
    y = para(c, "The default inactivity draw applies after <b>40 consecutive king moves</b>, counting both sides together, without a capture or promotion. Count each player's move separately. A capture or a move by an uncrowned piece resets the count.", M, y, W-2*M)-24
    y = heading(c, "Ready to play?", M, y)
    y = para(c, 'Check the setup together, then use the separate classroom activity for a fresh position. Rules: <link href="https://filipinodama.com/learn"><b>filipinodama.com/learn</b></link>. Tagalog: <link href="https://filipinodama.com/tl/learn"><b>filipinodama.com/tl/learn</b></link>. Practice: <link href="https://filipinodama.com/play"><b>filipinodama.com/play</b></link>.', M, y, W-2*M)-24
    y = heading(c, "Classroom connection", M, y)
    y = para(c, "Dama is played in Filipino homes, plazas and neighborhoods. For a classroom game, draw a board on paper or cardboard and use 12 bottle caps or counters per side.", M, y, W-2*M)-13
    y = para(c, "<b>Words to know:</b> <i>sapilitang kain</i> means mandatory capture. <i>Lumilipad na dama</i> means flying king. <i>Tabla</i> means a draw.", M, y, W-2*M)-13
    y = heading(c, "Compare with American checkers", M, y-5)
    rows = [("Rule", "Filipino Dama", "American checkers"), ("Men capture backward", "Yes", "No"), ("King movement", "Long-range diagonal", "One square"), ("Capture choice", "Most pieces required", "Any capture")]
    row_h = 23
    assert y - row_h*len(rows) >= 50, "Comparison would collide with the footer"
    for index, row in enumerate(rows):
        top = y-index*row_h
        c.setFillColor(colors.HexColor("#eeeaf3" if index == 0 else "#f6f5f2" if index % 2 else "#ffffff"))
        c.rect(M, top-row_h, W-2*M, row_h, fill=1, stroke=0)
        c.setFillColor(INK); c.setFont("Helvetica-Bold" if index == 0 else "Helvetica", 9)
        for xx, value in zip((M+8, M+178, M+345), row):
            c.drawString(xx, top-15, value)
    footer(c, "RULES GUIDE", 2); c.save()


def activity():
    c = canvas.Canvas(str(OUT / "dama-classroom-activity.pdf"), pagesize=A4)
    c.setTitle("Filipino Dama classroom activity and teacher key")
    c.setAuthor("FilipinoDama.com")
    header(c, "Student activity  /  print page 1", "Try a dama capture", "Use a pencil and the board below. You do not need a physical board or pieces.")
    c.setFont("Helvetica", 10); c.setFillColor(INK)
    c.drawString(M, H-131, "Name:"); writing(c, M+39, H-134, 220)
    c.drawString(M+291, H-131, "Date:"); writing(c, M+322, H-134, 120)
    size=244; board(c, M, 433, size, {18:"red",22:"blue"}, worksheet=True)
    x=M+263; width=W-M-x
    y=heading(c, "The position", x, 677)
    y=para(c, "<b>Only two pieces are on the board:</b> a red man on 18 and a blue man on 22. Every other square is empty. Red moves upward and it is red's turn.", x, y, width)-13
    y=para(c, "A man captures by jumping over a diagonally adjacent opposing piece to the empty square immediately beyond. It can jump backward, and a capture is mandatory.", x, y, width, SMALL)-14
    y=para(c, "<b>On the diagram:</b> Draw an arrow for the jump and circle the landing square.", x, y, width, SMALL)-14
    para(c, "<b>Discuss with a partner:</b> Which way does red normally move?", x, y, width, SMALL)
    para(c, "Blue has a double ring and red has one. Numbers label dark squares.", M, 422, W-2*M, SMALL)
    y=heading(c, "Your turn", M, 392)
    y=para(c, "<b>1.</b> What square must red land on, and which piece does it jump?", M, y, W-2*M)
    writing(c, M+10, y-20, W-2*M-20, 2)
    y=para(c, "<b>2.</b> Why must red capture instead of moving without a jump?", M, y-58, W-2*M)
    writing(c, M+10, y-20, W-2*M-20, 2)
    y=para(c, "<b>3.</b> If a man reaches the far row during a capture, what happens to its turn?", M, y-58, W-2*M)
    writing(c, M+10, y-20, W-2*M-20, 2)
    y=para(c, "<b>4.</b> If one line captures two pieces and another captures three, which must you choose?", M, y-58, W-2*M)
    writing(c, M+10, y-20, W-2*M-20, 1)
    footer(c, "STUDENT ACTIVITY", 1); c.showPage()
    header(c, "Teacher key  /  keep separate", "Answers and discussion", "For the student activity on page 1.")
    y=heading(c, "1  The required capture", M, H-151)
    y=para(c, "<b>18 x 25</b>, jumping the blue man on 22. The red man jumps backward and lands on the empty square immediately beyond blue. Remove blue when the capture ends.", M, y, 292)-24
    y=heading(c, "2  Why it is compulsory", M, y)
    y=para(c, "Capturing is mandatory. In this position there is one capture, so a move without a jump is illegal. The capture ends because no opposing pieces remain.", M, y, 292)-24
    y=heading(c, "3  Reaching the far row", M, y)
    y=para(c, "The man is crowned a dama (flying king), and its capture chain ends immediately. It moves as a king on a later turn.", M, y, 292)-24
    y=heading(c, "4  Maximum capture", M, y)
    y=para(c, "Choose the line taking three pieces. The default rule requires the greatest number captured.", M, y, W-2*M)-24
    y=heading(c, "A 10-minute mini lesson", M, y)
    y=para(c, "<b>2 minutes - Read:</b> Review the position and remind students that red normally moves upward.", M, y, W-2*M)-15
    y=para(c, "<b>5 minutes - Work in pairs:</b> Trace 18 to 22 to 25, draw the jump, and answer the questions.", M, y, W-2*M)-15
    y=para(c, "<b>3 minutes - Explain:</b> Ask pairs why the backward capture is required and when a chain ends.", M, y, W-2*M)-15
    para(c, "<b>Extension:</b> Set up the starting position and ask partners to find a legal first move for red, such as 21-17.", M, y, W-2*M)
    board(c, W-M-156, H-307, 156, {18:"red",22:"blue"})
    # A narrow line follows the upper-right edges of the diagonal squares, avoiding labels.
    c.setStrokeColor(GOLD); c.setFillColor(GOLD); c.setLineWidth(2)
    c.line(W-M-156+3.82*19.5, H-307+3.18*19.5, W-M-156+1.82*19.5, H-307+1.18*19.5)
    c.circle(W-M-156+1.82*19.5, H-307+1.18*19.5, 2.5, fill=1, stroke=0)
    footer(c, "TEACHER KEY", 2); c.save()


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    guide()
    activity()
