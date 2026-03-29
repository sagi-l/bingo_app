from flask import Flask, render_template
import random

app = Flask(__name__)

PHRASES = [
    ("אכלתי/האכלתי ילדיי בממתקים וחטיפים במקום ארוחה", "candy"),
    ("קיללתי את ההתראה בקול רם", "megaphone"),
    ("תפסה אותי אזעקה בנסיעה", "car"),
    ("שתיתי אלכוהול בזמן או במקום לא מותאם", "wine"),
    ("לא התעוררתי לאזעקה", "sleep"),
    ("השכנים שלי ראו אותי בפיג׳מה", "pajamas"),
    ("מצאתי את עצמי במקלט עם זרים", "shelter"),
    ("נקלעתי לריב סוער במקלט", "fight"),
    ("לא זכרתי איזה יום זה היום", "calendar"),
    ("לבשתי בגדים מלוכלכים כי נשבר לי לכבס", "shirt"),
    ("דילגתי על מקלחת כדי שלא תתפוס אותי אזעקה", "shower"),
    ("זרקתי ניחושים למתי המלחמה תסתיים", "crystal"),
    ("שלחתי ״אתם בסדר??״ לכולם", "phone"),
    ("הייתי בטוחה ששמעתי אזעקה למרות שלא הייתה", "ghost"),
    ("אכלתי אוכל מנחם בשעות הזויות", "pizza"),
    ("הצטרפתי לקבוצות דיווחי התראות ונפילות", "bell"),
    ("זיהיתי יירוט / נפילה / מצרר לפי הסאונד", "ear"),
    ("שיקרתי שהבום הוא משהו אחר כדי לא להחליץ", "pinocchio"),
    ("מצאתי את עצמי מתגעגע.ת לקורונה", "mask"),
    ("נפלתי או נפצעתי בדרך למרחב המוגן", "fall"),
    ("אמרתי ״יהיה טוב״ בלי להאמין", "rainbow"),
    ("עשיתי קניות מופרזות של אוכל יבש ומים", "cart"),
    ("אמרתי שזו הפעם האחרונה שאני הולך למרחב המוגן הלילה", "run"),
    ("זה הכול החלטה של טראמפ", "trump"),
]

ICONS = {
"candy": """
  <circle cx='45' cy='55' r='22' fill='#f5dfc0' stroke='#c8966a' stroke-width='2.5'/>
  <line x1='36' y1='46' x2='54' y2='64' stroke='#e05a5a' stroke-width='3' stroke-linecap='round'/>
  <line x1='54' y1='46' x2='36' y2='64' stroke='#e05a5a' stroke-width='3' stroke-linecap='round'/>
  <rect x='10' y='18' width='28' height='24' rx='6' fill='#ff8fab' stroke='#c75b7a' stroke-width='2'/>
  <rect x='52' y='12' width='26' height='28' rx='5' fill='#ffc857' stroke='#d4a017' stroke-width='2'/>
  <line x1='58' y1='20' x2='72' y2='20' stroke='#d4a017' stroke-width='1.5' stroke-linecap='round'/>
  <line x1='58' y1='26' x2='72' y2='26' stroke='#d4a017' stroke-width='1.5' stroke-linecap='round'/>
  <line x1='58' y1='32' x2='72' y2='32' stroke='#d4a017' stroke-width='1.5' stroke-linecap='round'/>
  <circle cx='24' cy='10' r='8' fill='#fde68a' stroke='#c8966a' stroke-width='1.5'/>
  <circle cx='21' cy='9' r='1.2' fill='#333'/>
  <circle cx='27' cy='9' r='1.2' fill='#333'/>
  <path d='M21 12 Q24 15 27 12' stroke='#333' stroke-width='1.2' fill='none' stroke-linecap='round'/>
""",
"megaphone": """
  <circle cx='30' cy='28' r='14' fill='#fde68a' stroke='#c8966a' stroke-width='2'/>
  <circle cx='25' cy='25' r='2' fill='#333'/>
  <circle cx='35' cy='25' r='2' fill='#333'/>
  <path d='M23 32 Q30 42 37 32' stroke='#c75b7a' stroke-width='2' fill='#c75b7a'/>
  <circle cx='20' cy='31' r='4' fill='#ff8fab' opacity='0.5'/>
  <circle cx='40' cy='31' r='4' fill='#ff8fab' opacity='0.5'/>
  <rect x='44' y='10' width='38' height='28' rx='8' fill='#fff' stroke='#6c3fc7' stroke-width='2'/>
  <path d='M44 30 L38 42 L50 36' fill='#fff' stroke='#6c3fc7' stroke-width='2' stroke-linejoin='round'/>
  <text x='63' y='29' text-anchor='middle' font-size='15' font-family='sans-serif' fill='#e05a5a' font-weight='bold'>!@#</text>
  <rect x='20' y='62' width='50' height='18' rx='5' fill='#e05a5a' stroke='#c03030' stroke-width='2'/>
  <rect x='38' y='54' width='14' height='12' rx='3' fill='#c03030'/>
  <path d='M30 62 L25 52 M45 54 L45 48 M60 62 L65 52' stroke='#ffc857' stroke-width='2' stroke-linecap='round'/>
""",
"car": """
  <rect x='0' y='65' width='90' height='18' fill='#888' rx='3'/>
  <rect x='10' y='72' width='14' height='4' rx='2' fill='#fff'/>
  <rect x='38' y='72' width='14' height='4' rx='2' fill='#fff'/>
  <rect x='65' y='72' width='14' height='4' rx='2' fill='#fff'/>
  <rect x='8' y='50' width='55' height='22' rx='8' fill='#7b9cff' stroke='#3a5fc8' stroke-width='2'/>
  <path d='M16 50 Q22 30 48 30 Q60 30 63 50' fill='#b8c8ff' stroke='#3a5fc8' stroke-width='2'/>
  <rect x='20' y='33' width='16' height='14' rx='3' fill='#d0e8ff' stroke='#3a5fc8' stroke-width='1.5'/>
  <rect x='40' y='33' width='16' height='14' rx='3' fill='#d0e8ff' stroke='#3a5fc8' stroke-width='1.5'/>
  <circle cx='22' cy='72' r='8' fill='#333' stroke='#555' stroke-width='1.5'/>
  <circle cx='22' cy='72' r='3.5' fill='#888'/>
  <circle cx='55' cy='72' r='8' fill='#333' stroke='#555' stroke-width='1.5'/>
  <circle cx='55' cy='72' r='3.5' fill='#888'/>
  <circle cx='28' cy='38' r='5' fill='#fde68a'/>
  <path d='M25 40 Q28 37 31 40' stroke='#333' stroke-width='1' fill='none'/>
  <circle cx='26' cy='37' r='1' fill='#333'/>
  <circle cx='30' cy='37' r='1' fill='#333'/>
  <circle cx='75' cy='35' r='10' fill='#ff4444' opacity='0.85'/>
  <circle cx='75' cy='35' r='6' fill='#ff8888'/>
  <path d='M65 20 L70 30 M75 18 L75 28 M85 20 L80 30' stroke='#ffc857' stroke-width='2.5' stroke-linecap='round'/>
""",
"wine": """
  <path d='M35 15 Q28 35 22 48 Q18 56 30 60 L30 72 L22 78 L58 78 L50 72 L50 60 Q62 56 58 48 Q52 35 45 15 Z'
        fill='#c084c4' stroke='#8b3fa8' stroke-width='2'/>
  <ellipse cx='40' cy='15' rx='16' ry='5' fill='#d4a8d8' stroke='#8b3fa8' stroke-width='1.5'/>
  <ellipse cx='40' cy='55' rx='12' ry='4' fill='#a855a8' opacity='0.5'/>
  <circle cx='72' cy='20' r='14' fill='#fff' stroke='#6c3fc7' stroke-width='2.5'/>
  <line x1='72' y1='20' x2='72' y2='10' stroke='#333' stroke-width='2' stroke-linecap='round'/>
  <line x1='72' y1='20' x2='80' y2='22' stroke='#333' stroke-width='2' stroke-linecap='round'/>
  <circle cx='72' cy='20' r='1.5' fill='#333'/>
  <path d='M14 22 Q8 28 14 34 Q6 30 10 22 Q12 18 14 22' fill='#ffc857' stroke='#d4a017' stroke-width='1'/>
  <circle cx='20' cy='18' r='1.5' fill='#ffc857'/>
""",
"sleep": """
  <rect x='8' y='48' width='74' height='30' rx='12' fill='#c8d8ff' stroke='#7b9cff' stroke-width='2'/>
  <rect x='8' y='58' width='74' height='22' rx='10' fill='#ff8fab' stroke='#c75b7a' stroke-width='2'/>
  <circle cx='45' cy='52' r='16' fill='#fde68a' stroke='#c8966a' stroke-width='2'/>
  <path d='M37 49 Q40 46 43 49' stroke='#333' stroke-width='2' fill='none' stroke-linecap='round'/>
  <path d='M47 49 Q50 46 53 49' stroke='#333' stroke-width='2' fill='none' stroke-linecap='round'/>
  <text x='64' y='32' font-size='11' fill='#6c3fc7' font-family='sans-serif' font-weight='bold'>Z</text>
  <text x='70' y='22' font-size='14' fill='#6c3fc7' font-family='sans-serif' font-weight='bold'>Z</text>
  <text x='78' y='12' font-size='17' fill='#6c3fc7' font-family='sans-serif' font-weight='bold'>Z</text>
  <circle cx='18' cy='22' r='9' fill='#e05a5a' opacity='0.3'/>
""",
"pajamas": """
  <circle cx='28' cy='18' r='11' fill='#fde68a' stroke='#c8966a' stroke-width='2'/>
  <circle cx='24' cy='15' r='1.5' fill='#333'/>
  <circle cx='32' cy='15' r='1.5' fill='#333'/>
  <path d='M24 21 Q28 25 32 21' stroke='#333' stroke-width='1.5' fill='none' stroke-linecap='round'/>
  <rect x='16' y='30' width='24' height='35' rx='6' fill='#a5f3fc' stroke='#0891b2' stroke-width='2'/>
  <circle cx='22' cy='38' r='2.5' fill='#0891b2'/>
  <circle cx='30' cy='44' r='2.5' fill='#0891b2'/>
  <circle cx='22' cy='50' r='2.5' fill='#0891b2'/>
  <circle cx='30' cy='56' r='2.5' fill='#0891b2'/>
  <rect x='16' y='58' width='10' height='20' rx='4' fill='#a5f3fc' stroke='#0891b2' stroke-width='2'/>
  <rect x='30' y='58' width='10' height='20' rx='4' fill='#a5f3fc' stroke='#0891b2' stroke-width='2'/>
  <rect x='56' y='30' width='28' height='38' rx='4' fill='#d4a8d8' stroke='#8b3fa8' stroke-width='2'/>
  <rect x='62' y='36' width='16' height='14' rx='3' fill='#a5f3fc' stroke='#0891b2' stroke-width='1.5'/>
  <circle cx='70' cy='26' r='9' fill='#fde68a' stroke='#c8966a' stroke-width='1.5'/>
  <circle cx='67' cy='25' r='1.2' fill='#333'/>
  <circle cx='73' cy='25' r='1.2' fill='#333'/>
  <circle cx='74' cy='23' r='3' fill='#fff' stroke='#333' stroke-width='1'/>
  <circle cx='74' cy='23' r='1.5' fill='#333'/>
""",
"shelter": """
  <rect x='5' y='35' width='80' height='50' rx='5' fill='#d1d5db' stroke='#6b7280' stroke-width='2'/>
  <polygon points='5,35 45,10 85,35' fill='#9ca3af' stroke='#6b7280' stroke-width='2'/>
  <rect x='30' y='18' width='30' height='14' rx='3' fill='#ffc857' stroke='#d4a017' stroke-width='1.5'/>
  <text x='45' y='29' text-anchor='middle' font-size='9' fill='#333' font-family='sans-serif' font-weight='bold'>מקלט</text>
  <circle cx='22' cy='52' r='8' fill='#fde68a' stroke='#c8966a' stroke-width='1.5'/>
  <rect x='14' y='62' width='16' height='18' rx='5' fill='#7b9cff' stroke='#3a5fc8' stroke-width='1.5'/>
  <circle cx='45' cy='50' r='8' fill='#ffb4b4' stroke='#c75b7a' stroke-width='1.5'/>
  <rect x='37' y='60' width='16' height='18' rx='5' fill='#ff8fab' stroke='#c75b7a' stroke-width='1.5'/>
  <circle cx='68' cy='52' r='8' fill='#d4edda' stroke='#2d6a4f' stroke-width='1.5'/>
  <rect x='60' y='62' width='16' height='18' rx='5' fill='#52b788' stroke='#2d6a4f' stroke-width='1.5'/>
  <line x1='42' y1='52' x2='48' y2='52' stroke='#333' stroke-width='1.5' stroke-linecap='round'/>
""",
"fight": """
  <circle cx='22' cy='22' r='12' fill='#fde68a' stroke='#c8966a' stroke-width='2'/>
  <path d='M17 25 Q22 30 27 25' stroke='#c75b7a' stroke-width='2' fill='none'/>
  <path d='M16 17 Q22 14 28 17' stroke='#333' stroke-width='2' fill='none'/>
  <circle cx='17' cy='20' r='2' fill='#333'/>
  <circle cx='27' cy='20' r='2' fill='#333'/>
  <rect x='10' y='34' width='24' height='28' rx='6' fill='#ff8fab' stroke='#c75b7a' stroke-width='2'/>
  <circle cx='68' cy='22' r='12' fill='#fde68a' stroke='#c8966a' stroke-width='2'/>
  <path d='M63 25 Q68 30 73 25' stroke='#c75b7a' stroke-width='2' fill='none'/>
  <path d='M62 17 Q68 14 74 17' stroke='#333' stroke-width='2' fill='none'/>
  <circle cx='63' cy='20' r='2' fill='#333'/>
  <circle cx='73' cy='20' r='2' fill='#333'/>
  <rect x='56' y='34' width='24' height='28' rx='6' fill='#7b9cff' stroke='#3a5fc8' stroke-width='2'/>
  <text x='45' y='32' text-anchor='middle' font-size='22' fill='#e05a5a' font-family='sans-serif'>⚡</text>
  <circle cx='45' cy='50' r='8' fill='#ffc857' stroke='#d4a017' stroke-width='1.5'/>
  <text x='45' y='55' text-anchor='middle' font-size='10' fill='#333' font-family='sans-serif' font-weight='bold'>!!</text>
""",
"calendar": """
  <rect x='12' y='20' width='66' height='58' rx='8' fill='#fff' stroke='#6c3fc7' stroke-width='2.5'/>
  <rect x='12' y='20' width='66' height='22' rx='8' fill='#6c3fc7'/>
  <rect x='12' y='34' width='66' height='8' fill='#6c3fc7'/>
  <rect x='28' y='14' width='6' height='14' rx='3' fill='#333'/>
  <rect x='56' y='14' width='6' height='14' rx='3' fill='#333'/>
  <text x='45' y='66' text-anchor='middle' font-size='28' fill='#e05a5a' font-family='sans-serif' font-weight='bold'>?</text>
  <text x='20' y='48' font-size='7' fill='#ccc' font-family='sans-serif'>א ב ג ד ה ו ש</text>
  <circle cx='72' cy='72' r='10' fill='#fde68a' stroke='#c8966a' stroke-width='1.5'/>
  <circle cx='68' cy='70' r='1.5' fill='#333'/>
  <circle cx='76' cy='70' r='1.5' fill='#333'/>
  <path d='M68 75 Q72 73 76 75' stroke='#333' stroke-width='1.5' fill='none'/>
""",
"shirt": """
  <path d='M25 20 L10 35 L22 40 L22 78 L68 78 L68 40 L80 35 L65 20 Q55 30 45 28 Q35 30 25 20Z'
        fill='#a5f3fc' stroke='#0891b2' stroke-width='2'/>
  <ellipse cx='35' cy='50' rx='8' ry='6' fill='#b45309' opacity='0.6' transform='rotate(-15 35 50)'/>
  <ellipse cx='55' cy='62' rx='6' ry='5' fill='#92400e' opacity='0.5' transform='rotate(20 55 62)'/>
  <circle cx='45' cy='42' r='4' fill='#78350f' opacity='0.4'/>
  <path d='M75 30 Q80 25 75 20' stroke='#9ca3af' stroke-width='1.5' fill='none' stroke-linecap='round'/>
  <path d='M80 38 Q86 32 80 26' stroke='#9ca3af' stroke-width='1.5' fill='none' stroke-linecap='round'/>
""",
"shower": """
  <rect x='52' y='10' width='8' height='28' rx='4' fill='#9ca3af' stroke='#6b7280' stroke-width='2'/>
  <circle cx='56' cy='42' r='12' fill='#d1d5db' stroke='#6b7280' stroke-width='2'/>
  <path d='M48 54 Q46 60 50 62 Q54 64 56 60 Q58 56 54 54 Q51 50 48 54Z' fill='#93c5fd' opacity='0.4'/>
  <path d='M62 58 Q60 64 64 66 Q68 68 70 64 Q72 60 68 58 Q65 54 62 58Z' fill='#93c5fd' opacity='0.4'/>
  <line x1='35' y1='35' x2='75' y2='75' stroke='#e05a5a' stroke-width='6' stroke-linecap='round'/>
  <line x1='75' y1='35' x2='35' y2='75' stroke='#e05a5a' stroke-width='6' stroke-linecap='round'/>
  <rect x='8' y='60' width='24' height='14' rx='4' fill='#e05a5a' stroke='#c03030' stroke-width='1.5'/>
  <rect x='16' y='52' width='8' height='10' rx='2' fill='#c03030'/>
  <path d='M12 60 L9 52 M20 52 L20 48 M28 60 L31 52' stroke='#ffc857' stroke-width='1.5' stroke-linecap='round'/>
""",
"crystal": """
  <circle cx='45' cy='48' r='28' fill='#c4b5fd' stroke='#7c3aed' stroke-width='2.5'/>
  <ellipse cx='45' cy='74' rx='18' ry='6' fill='#7c3aed' opacity='0.4'/>
  <ellipse cx='45' cy='72' rx='14' ry='5' fill='#5b21b6'/>
  <text x='45' y='58' text-anchor='middle' font-size='26' fill='#fff' font-family='sans-serif' font-weight='bold' opacity='0.85'>?</text>
  <text x='14' y='24' font-size='12' fill='#ffc857' font-family='sans-serif'>✦</text>
  <text x='70' y='20' font-size='9' fill='#ffc857' font-family='sans-serif'>✦</text>
  <text x='76' y='42' font-size='7' fill='#ffc857' font-family='sans-serif'>✦</text>
""",
"phone": """
  <rect x='28' y='15' width='34' height='60' rx='8' fill='#1a1a2e' stroke='#6c3fc7' stroke-width='2'/>
  <rect x='32' y='22' width='26' height='42' rx='4' fill='#e0d7ff'/>
  <circle cx='45' cy='68' r='3' fill='#6c3fc7'/>
  <rect x='5' y='12' width='26' height='16' rx='6' fill='#fff' stroke='#6c3fc7' stroke-width='1.5'/>
  <path d='M20 28 L15 36 L26 30' fill='#fff' stroke='#6c3fc7' stroke-width='1.5' stroke-linejoin='round'/>
  <text x='18' y='24' text-anchor='middle' font-size='8' fill='#6c3fc7' font-family='sans-serif' font-weight='bold'>בסדר?</text>
  <rect x='60' y='8' width='26' height='16' rx='6' fill='#fff' stroke='#6c3fc7' stroke-width='1.5'/>
  <path d='M65 24 L63 32 L72 28' fill='#fff' stroke='#6c3fc7' stroke-width='1.5' stroke-linejoin='round'/>
  <text x='73' y='20' text-anchor='middle' font-size='8' fill='#6c3fc7' font-family='sans-serif' font-weight='bold'>בסדר?</text>
  <rect x='35' y='30' width='20' height='10' rx='3' fill='#6c3fc7'/>
  <text x='45' y='38' text-anchor='middle' font-size='7' fill='#fff' font-family='sans-serif'>שלום!!</text>
  <text x='35' y='52' font-size='7' fill='#52b788' font-family='sans-serif'>✓✓✓✓</text>
""",
"ghost": """
  <circle cx='45' cy='40' r='22' fill='#fde68a' stroke='#c8966a' stroke-width='2'/>
  <circle cx='36' cy='36' r='5' fill='#fff' stroke='#333' stroke-width='1.5'/>
  <circle cx='36' cy='36' r='2.5' fill='#333'/>
  <circle cx='54' cy='36' r='5' fill='#fff' stroke='#333' stroke-width='1.5'/>
  <circle cx='54' cy='36' r='2.5' fill='#333'/>
  <ellipse cx='45' cy='48' rx='5' ry='4' fill='#c75b7a'/>
  <path d='M60 24 Q62 18 64 24 Q64 28 60 28 Q60 28 60 24Z' fill='#93c5fd'/>
  <circle cx='45' cy='13' r='10' fill='#e0d7ff' stroke='#6c3fc7' stroke-width='1.5' opacity='0.65'/>
  <path d='M35 13 Q35 23 38 23 Q41 18 44 23 Q47 18 50 23 Q53 18 55 23 L55 13 A10 10 0 0 0 35 13Z'
        fill='#e0d7ff' stroke='#6c3fc7' stroke-width='1.5' opacity='0.65'/>
  <text x='24' y='12' font-size='10' fill='#6c3fc7' font-family='sans-serif' font-weight='bold'>?</text>
  <text x='62' y='10' font-size='10' fill='#6c3fc7' font-family='sans-serif' font-weight='bold'>?</text>
  <line x1='34' y1='28' x2='28' y2='20' stroke='#fde68a' stroke-width='5' stroke-linecap='round'/>
  <line x1='56' y1='28' x2='62' y2='20' stroke='#fde68a' stroke-width='5' stroke-linecap='round'/>
""",
"pizza": """
  <path d='M14 22 Q8 28 14 34 Q6 30 10 22 Q12 10 14 22' fill='#ffc857' stroke='#d4a017' stroke-width='1.5'/>
  <circle cx='70' cy='14' r='2' fill='#ffc857'/>
  <polygon points='45,20 10,75 80,75' fill='#fbbf24' stroke='#d97706' stroke-width='2'/>
  <polygon points='45,28 16,72 74,72' fill='#ef4444' opacity='0.7'/>
  <circle cx='40' cy='50' r='5' fill='#fde68a' stroke='#d4a017' stroke-width='1'/>
  <circle cx='55' cy='45' r='4' fill='#fde68a' stroke='#d4a017' stroke-width='1'/>
  <circle cx='35' cy='60' r='4' fill='#fde68a' stroke='#d4a017' stroke-width='1'/>
  <path d='M10 75 Q45 85 80 75' fill='#c8966a' stroke='#8b5e3c' stroke-width='2'/>
  <circle cx='76' cy='54' r='10' fill='#fde68a' stroke='#c8966a' stroke-width='1.5'/>
  <circle cx='72' cy='51' r='1.5' fill='#333'/>
  <circle cx='80' cy='51' r='1.5' fill='#333'/>
  <path d='M71 57 Q76 62 81 57' stroke='#333' stroke-width='1.5' fill='none' stroke-linecap='round'/>
""",
"bell": """
  <rect x='20' y='18' width='30' height='54' rx='7' fill='#1a1a2e' stroke='#6c3fc7' stroke-width='2'/>
  <rect x='24' y='26' width='22' height='34' rx='3' fill='#e0d7ff'/>
  <circle cx='35' cy='64' r='2.5' fill='#6c3fc7'/>
  <circle cx='52' cy='22' r='5' fill='#e05a5a'/>
  <text x='52' y='26' text-anchor='middle' font-size='7' fill='#fff' font-family='sans-serif' font-weight='bold'>99</text>
  <rect x='26' y='28' width='18' height='5' rx='2' fill='#6c3fc7' opacity='0.8'/>
  <rect x='26' y='36' width='14' height='5' rx='2' fill='#ff8fab' opacity='0.8'/>
  <rect x='26' y='44' width='18' height='5' rx='2' fill='#52b788' opacity='0.8'/>
  <text x='62' y='42' font-size='14' fill='#ffc857' font-family='sans-serif'>🔔</text>
  <text x='68' y='58' font-size='11' fill='#ffc857' font-family='sans-serif'>🔔</text>
  <text x='58' y='64' font-size='9' fill='#ffc857' font-family='sans-serif'>🔔</text>
""",
"ear": """
  <path d='M20 20 Q12 20 10 35 Q8 55 18 62 Q24 66 28 60 Q30 56 26 52 Q22 48 24 42 Q26 36 32 38 Q40 40 42 50 Q44 58 40 65 Q36 72 42 74 Q55 76 62 60 Q70 42 60 25 Q50 10 35 12 Q20 12 20 20Z'
        fill='#fde68a' stroke='#c8966a' stroke-width='2.5'/>
  <path d='M28 28 Q24 35 26 45 Q28 52 32 50' stroke='#c8966a' stroke-width='1.5' fill='none'/>
  <path d='M68 30 Q76 38 76 45 Q76 52 68 60' stroke='#6c3fc7' stroke-width='2.5' fill='none' stroke-linecap='round'/>
  <path d='M72 22 Q84 35 84 45 Q84 55 72 68' stroke='#6c3fc7' stroke-width='2' fill='none' stroke-linecap='round' opacity='0.5'/>
  <rect x='4' y='72' width='34' height='14' rx='4' fill='#ff8fab' stroke='#c75b7a' stroke-width='1.5'/>
  <text x='21' y='83' text-anchor='middle' font-size='8' fill='#fff' font-family='sans-serif' font-weight='bold'>יירוט?</text>
  <rect x='52' y='72' width='34' height='14' rx='4' fill='#ffc857' stroke='#d4a017' stroke-width='1.5'/>
  <text x='69' y='83' text-anchor='middle' font-size='8' fill='#333' font-family='sans-serif' font-weight='bold'>נפילה?</text>
""",
"pinocchio": """
  <circle cx='35' cy='38' r='20' fill='#fde68a' stroke='#c8966a' stroke-width='2'/>
  <circle cx='28' cy='34' r='3' fill='#fff' stroke='#333' stroke-width='1.5'/>
  <circle cx='29.5' cy='34' r='1.5' fill='#333'/>
  <circle cx='42' cy='34' r='3' fill='#fff' stroke='#333' stroke-width='1.5'/>
  <circle cx='43.5' cy='34' r='1.5' fill='#333'/>
  <path d='M35 40 L75 44 Q78 45 75 47 L35 44' fill='#c8966a' stroke='#8b5e3c' stroke-width='1.5'/>
  <path d='M28 46 Q35 52 42 46' stroke='#333' stroke-width='1.5' fill='none' stroke-linecap='round'/>
  <rect x='52' y='10' width='34' height='20' rx='6' fill='#fff' stroke='#6c3fc7' stroke-width='1.5'/>
  <path d='M58 30 L55 38 L64 33' fill='#fff' stroke='#6c3fc7' stroke-width='1.5' stroke-linejoin='round'/>
  <text x='69' y='22' text-anchor='middle' font-size='7.5' fill='#6c3fc7' font-family='sans-serif' font-weight='bold'>רעם!</text>
  <text x='69' y='30' text-anchor='middle' font-size='7' fill='#6c3fc7' font-family='sans-serif'>בטח...</text>
  <circle cx='15' cy='72' r='12' fill='#ffc857' opacity='0.8'/>
  <circle cx='15' cy='72' r='7' fill='#ef4444' opacity='0.8'/>
""",
"mask": """
  <path d='M15 35 Q15 25 45 25 Q75 25 75 35 L78 52 Q78 68 45 68 Q12 68 12 52 Z'
        fill='#a5f3fc' stroke='#0891b2' stroke-width='2.5'/>
  <path d='M15 38 Q8 40 8 50 Q8 58 15 58' stroke='#0891b2' stroke-width='2' fill='none' stroke-linecap='round'/>
  <path d='M75 38 Q82 40 82 50 Q82 58 75 58' stroke='#0891b2' stroke-width='2' fill='none' stroke-linecap='round'/>
  <circle cx='32' cy='22' r='9' fill='#ff8fab' stroke='#c75b7a' stroke-width='1.5'/>
  <path d='M27 20 Q32 15 37 20 Q37 25 32 28 Q27 25 27 20Z' fill='#e05a5a'/>
  <circle cx='58' cy='22' r='9' fill='#ff8fab' stroke='#c75b7a' stroke-width='1.5'/>
  <path d='M53 20 Q58 15 63 20 Q63 25 58 28 Q53 25 53 20Z' fill='#e05a5a'/>
  <text x='8' y='18' font-size='10' fill='#ffc857' font-family='sans-serif'>✦</text>
  <path d='M20 52 Q18 58 22 60 Q24 58 20 52Z' fill='#93c5fd'/>
""",
"fall": """
  <rect x='0' y='68' width='90' height='16' rx='4' fill='#d4a8d8' stroke='#8b3fa8' stroke-width='2'/>
  <circle cx='55' cy='58' r='12' fill='#fde68a' stroke='#c8966a' stroke-width='2'/>
  <line x1='50' y1='52' x2='54' y2='56' stroke='#e05a5a' stroke-width='2' stroke-linecap='round'/>
  <line x1='54' y1='52' x2='50' y2='56' stroke='#e05a5a' stroke-width='2' stroke-linecap='round'/>
  <line x1='58' y1='52' x2='62' y2='56' stroke='#e05a5a' stroke-width='2' stroke-linecap='round'/>
  <line x1='62' y1='52' x2='58' y2='56' stroke='#e05a5a' stroke-width='2' stroke-linecap='round'/>
  <rect x='30' y='64' width='30' height='10' rx='5' fill='#7b9cff' stroke='#3a5fc8' stroke-width='2'/>
  <line x1='44' y1='64' x2='32' y2='48' stroke='#fde68a' stroke-width='8' stroke-linecap='round'/>
  <line x1='56' y1='64' x2='44' y2='44' stroke='#fde68a' stroke-width='8' stroke-linecap='round'/>
  <text x='15' y='50' font-size='14' fill='#ffc857' font-family='sans-serif'>✦</text>
  <text x='72' y='45' font-size='10' fill='#ffc857' font-family='sans-serif'>✦</text>
  <path d='M12 28 L25 28 L25 22 L35 32 L25 42 L25 36 L12 36 Z' fill='#52b788' stroke='#2d6a4f' stroke-width='1.5'/>
""",
"rainbow": """
  <circle cx='45' cy='45' r='25' fill='#fde68a' stroke='#c8966a' stroke-width='2.5'/>
  <path d='M33 50 Q45 62 57 50' stroke='#333' stroke-width='2.5' fill='none' stroke-linecap='round'/>
  <circle cx='36' cy='38' r='4' fill='#fff' stroke='#333' stroke-width='1.5'/>
  <circle cx='36' cy='38' r='2' fill='#333'/>
  <circle cx='54' cy='38' r='4' fill='#fff' stroke='#333' stroke-width='1.5'/>
  <circle cx='54' cy='38' r='2' fill='#333'/>
  <path d='M62 30 Q64 24 66 30 Q66 35 62 35Z' fill='#93c5fd'/>
  <path d='M68 36 Q70 30 72 36 Q72 41 68 41Z' fill='#93c5fd'/>
  <path d='M24 32 Q24 8 45 8 Q66 8 66 32' stroke='#ef4444' stroke-width='3' fill='none'/>
  <path d='M28 34 Q28 13 45 13 Q62 13 62 34' stroke='#fbbf24' stroke-width='3' fill='none'/>
  <path d='M32 36 Q32 18 45 18 Q58 18 58 36' stroke='#52b788' stroke-width='3' fill='none'/>
""",
"cart": """
  <path d='M10 28 L16 28 L24 62 L72 62 L80 32 L22 32' fill='none' stroke='#333' stroke-width='3' stroke-linecap='round' stroke-linejoin='round'/>
  <line x1='10' y1='28' x2='6' y2='18' stroke='#333' stroke-width='3' stroke-linecap='round'/>
  <circle cx='30' cy='70' r='6' fill='#333'/>
  <circle cx='64' cy='70' r='6' fill='#333'/>
  <rect x='28' y='18' width='10' height='20' rx='3' fill='#93c5fd' stroke='#3b82f6' stroke-width='1.5'/>
  <rect x='28' y='14' width='10' height='6' rx='2' fill='#60a5fa'/>
  <rect x='42' y='16' width='10' height='22' rx='3' fill='#93c5fd' stroke='#3b82f6' stroke-width='1.5'/>
  <rect x='42' y='12' width='10' height='6' rx='2' fill='#60a5fa'/>
  <rect x='56' y='20' width='12' height='18' rx='3' fill='#d1d5db' stroke='#6b7280' stroke-width='1.5'/>
  <rect x='34' y='8' width='10' height='18' rx='3' fill='#fca5a5' stroke='#ef4444' stroke-width='1.5'/>
  <rect x='68' y='10' width='16' height='22' rx='3' fill='#fff' stroke='#6c3fc7' stroke-width='1.5'/>
  <line x1='71' y1='16' x2='81' y2='16' stroke='#333' stroke-width='1'/>
  <line x1='71' y1='20' x2='81' y2='20' stroke='#333' stroke-width='1'/>
  <line x1='71' y1='24' x2='78' y2='24' stroke='#333' stroke-width='1'/>
""",
"run": """
  <path d='M14 16 Q8 24 16 32 Q6 26 9 16 Q11 8 14 16' fill='#ffc857' stroke='#d4a017' stroke-width='1.5'/>
  <circle cx='38' cy='28' r='10' fill='#fde68a' stroke='#c8966a' stroke-width='2'/>
  <circle cx='34' cy='25' r='1.5' fill='#333'/>
  <circle cx='42' cy='25' r='1.5' fill='#333'/>
  <path d='M34 31 Q38 35 42 31' stroke='#333' stroke-width='1.5' fill='none'/>
  <rect x='28' y='38' width='20' height='22' rx='6' fill='#a5f3fc' stroke='#0891b2' stroke-width='2'/>
  <circle cx='34' cy='44' r='2' fill='#0891b2'/>
  <circle cx='42' cy='50' r='2' fill='#0891b2'/>
  <line x1='32' y1='60' x2='24' y2='76' stroke='#fde68a' stroke-width='7' stroke-linecap='round'/>
  <line x1='44' y1='60' x2='52' y2='74' stroke='#fde68a' stroke-width='7' stroke-linecap='round'/>
  <rect x='62' y='40' width='24' height='28' rx='4' fill='#d1d5db' stroke='#6b7280' stroke-width='2'/>
  <polygon points='62,40 74,25 86,40' fill='#9ca3af' stroke='#6b7280' stroke-width='2'/>
  <rect x='5' y='68' width='40' height='14' rx='4' fill='#ff8fab' stroke='#c75b7a' stroke-width='1.5'/>
  <text x='25' y='78' text-anchor='middle' font-size='8' fill='#fff' font-family='sans-serif' font-weight='bold'>אחרון!</text>
""",
"trump": """
  <circle cx='45' cy='50' r='32' fill='#bfdbfe' stroke='#3b82f6' stroke-width='2.5'/>
  <ellipse cx='35' cy='42' rx='12' ry='16' fill='#86efac' stroke='#22c55e' stroke-width='1.5'/>
  <ellipse cx='58' cy='38' rx='10' ry='14' fill='#86efac' stroke='#22c55e' stroke-width='1.5'/>
  <ellipse cx='50' cy='62' rx='8' ry='8' fill='#86efac' stroke='#22c55e' stroke-width='1.5'/>
  <circle cx='72' cy='14' r='10' fill='#fde68a' stroke='#c8966a' stroke-width='2'/>
  <path d='M64 10 Q68 4 76 6 Q80 8 78 12' stroke='#d4a017' stroke-width='3' stroke-linecap='round' fill='none'/>
  <circle cx='68' cy='13' r='1.5' fill='#333'/>
  <circle cx='76' cy='13' r='1.5' fill='#333'/>
  <path d='M72 24 L72 38' stroke='#fde68a' stroke-width='6' stroke-linecap='round'/>
  <polygon points='66,36 78,36 72,46' fill='#fde68a' stroke='#c8966a' stroke-width='1.5'/>
  <rect x='5' y='6' width='18' height='12' rx='2' fill='#ef4444'/>
  <rect x='5' y='10' width='18' height='4' fill='#fff'/>
  <rect x='5' y='14' width='18' height='4' rx='1' fill='#ef4444'/>
  <rect x='5' y='6' width='8' height='8' fill='#1d4ed8'/>
""",
"star": """
  <polygon points='45,8 54,32 80,32 60,50 68,75 45,58 22,75 30,50 10,32 36,32'
           fill='#fbbf24' stroke='#d97706' stroke-width='2.5'/>
  <polygon points='45,18 51,32 66,32 55,42 59,58 45,48 31,58 35,42 24,32 39,32'
           fill='#fde68a'/>
  <text x='45' y='50' text-anchor='middle' font-size='14' fill='#92400e'
        font-family='sans-serif' font-weight='bold'>✓</text>
""",
}

@app.template_filter('enumerate')
def do_enumerate(iterable):
    return enumerate(iterable)

@app.route("/")
def index():
    shuffled = PHRASES.copy()
    random.shuffle(shuffled)
    cells = []
    phrase_iter = iter(shuffled)
    for i in range(25):
        if i == 12:
            cells.append({"text": "שרדתי\nלספר!", "icon": "star", "center": True})
        else:
            p = next(phrase_iter)
            cells.append({"text": p[0], "icon": p[1], "center": False})
    return render_template("index.html", cells=cells, icons=ICONS)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
