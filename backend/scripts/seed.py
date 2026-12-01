from app.models.course import Course
from app.models.course_lab import CourseLab
from app.models.section import Section
from app.models.study_plan import StudyPlan
from sqlalchemy.ext.asyncio import AsyncSession


async def seed(session: AsyncSession) -> None:
  study_plan = StudyPlan(year=2025)
  session.add(study_plan)
  await session.flush()

  theory_courses_data = [
    ("2501101", "álgebra lineal", 1, "A", 4),
    ("2501102", "estructuras discretas i", 1, "A", 4),
    ("2501103", "introducción al desarrollo de software", 1, "A", 5),
    ("2501104", "introducción a la ingeniería", 1, "A", 3),
    (
      "2501105",
      "relaciones humanas en empresas de desarrollo de software y base tecnológica",
      1,
      "A",
      2,
    ),
    ("2501106", "metodología del trabajo académico", 1, "A", 2),
    ("2501107", "matemática básica", 1, "A", 4),
    # -
    ("2501208", "cálculo en una variable", 1, "B", 5),
    ("2501209", "estructuras discretas ii", 1, "B", 3),
    ("2501210", "introducción al desarrollo web", 1, "B", 4),
    ("2501211", "desarrollo de software orientado a objetos", 1, "B", 4),
    ("2501212", "lingüística, comprensión y redacción académica", 1, "B", 3),
    ("2501213", "realidad nacional", 1, "B", 2),
    ("2501214", "taller de narrativa digital", 1, "B", 3),
    # -
    ("2502115", "cálculo en varias variables", 2, "A", 5),
    ("2502116", "estructura de datos y algoritmos", 2, "A", 4),
    ("2502117", "desarrollo de aplicaciones web", 2, "A", 4),
    ("2502118", "enfoque empresarial", 2, "A", 3),
    (
      "2502119",
      "desarrollo emocional, gestión de conflictos y liderazgo",
      2,
      "A",
      2,
    ),
    ("2502120", "inglés", 2, "A", 2),
    ("2502121", "ciudadanía e interculturalidad", 2, "A", 2),
    ("2502122", "taller de internet de las cosas", 2, "A", 2),
    # -
    (
      "2502223",
      "estadística matemática, probabilidades y métodos empíricos",
      2,
      "B",
      4,
    ),
    ("2502224", "arquitectura de computadoras", 2, "B", 3),
    ("2502225", "análisis y diseño de algoritmos", 2, "B", 4),
    ("2502226", "interacción humano computador", 2, "B", 3),
    ("2502227", "organización y métodos", 2, "B", 3),
    ("2502228", "ecología y conservación ambiental", 2, "B", 3),
    ("2502229", "políticas públicas y anticorrupción", 2, "B", 2),
  ]

  theory_courses = [
    Course(
      study_plan_id=study_plan.id,
      code=code,
      name=name,
      year=year,
      cycle=cycle,
      credits=credits,
    )
    for code, name, year, cycle, credits in theory_courses_data
  ]
  session.add_all(theory_courses)
  await session.flush()

  courses_with_lab = [
    "2501103",
    "2501210",
    "2501211",
    "2501214",
    "2502116",
    "2502117",
    "2502122",
    "2502223",
    "2502224",
    "2502225",
    "2502226",
    "2503130",
    "2503131",
    "2503132",
    "2503137",
    "2503238",
    "2503239",
    "2503240",
    "2503242",
    "2503243",
  ]

  course_labs = [
    CourseLab(course_id=course.id)
    for course in theory_courses
    if course.code in courses_with_lab
  ]

  session.add_all(course_labs)
  await session.flush()

  theory_section_schedule = [
    ("L:3,4,5;V:6,7", "L:14,15;M:13,14,15", "L:14,15;M:13,14,15"),
    ("X:3,4,5;J:3,4,5", "L:11,12,13;X:11,12,13", "X:3,4,5;J:3,4,5"),
    ("L:1,2;J:6,7", "L:9,10;M:9,10", "L:9,10;X:9,10"),
    ("L:6,7;X:6,7", "M:11,12;J:12,13", "L:6,7;X:6,7"),
    ("V:1,2,3", "J:9,10,11", "V:1,2,3"),
    ("M:4,5;V:4,5", "X:14,15;V:14,15"),  # Faltan C, D, E,
    ("M:1,2,3;J:1,2", "J:14,15;V:11,12,13", "X:9,10;V:8,9,10"),
    # -
    (
      "L:1,2;X:1,2,3;V:3,4",
      "L:13,14,15;X:14,15;V:11,12",
      "L:7,8;J:7,8;V:5,6,7",
    ),
    ("L:3,4;J:3,4", "X:12,13;J:12,13", "L:11,12;V:13,14"),
    ("V:1,2", "M:14,15", "J:14,15"),
    ("L:5,6;J:5,6", "L:9,10;M:12,13", "M:7,8;X:7,8"),
    ("M:1,2,3;J:1,2", "X:9,10,11;V:9,10", "M:1,2,3;J:1,2"),
    ("M:4,5,6", "J:9,10,11", "M:4,5,6"),
    ("X:4,5,6", "M:9,10,11", "X:4,5,6"),
    ("L:5,6;M:4,5,6;V:3,4", "L:13,14,15;X:14,15;J:14,15"),
    ("L:3,4;J:3,4", "M:9,10;J:9,10"),
    ("L:1,2", "L:9,10"),
    ("J:1,2;V:1,2", "J:11,12;V:14,15", "J:6,7;V:6,7"),
    ("X:5,6", "X:12,13"),
    ("M:1,2,3", "X:9,10,11"),
    ("X:1,2,3", "V:9,10,11"),  # Faltan C, D, E
    ("V:5", "J:13"),
    ("L:3,4;J:3,4", "L:11,12;V:11,12"),
    ("L:5,6,7", "J:11,12,13", "J:5,6,7"),
    ("X:6,7;V:3,4", "L:9,10;J:9,10", "M:7,8;V:7,8"),
    ("X:1,2,3", "M:11,12,13"),
    ("X:4,5;V:5,6", "L:13,14;V:13,14", "M:14,15;J:14,15"),
    ("M:1,2;J:1,2", "M:9,10;V:9,10", "L:1,2;V:1,2"),
    ("M:4,5,6", "X:9,10,11"),
  ]
  theory_professor_names_per_section_2026 = [
    (
      "APAZA VILLALTA, EDGAR WILFREDO ",
      "HIHUAÑA HALLASI, JUAN CARLOS",
      "ANCO TORRES, KELY FANY",
    ),
    (
      "SHARHORODSKA , OLHA",
      "SHARHORODSKA , OLHA",
      "APAZA ACEITUNO, RONI GUILLERMO",
    ),
    (
      "BENAVIDES ROJAS, ALEXANDER JAVIER",
      "AEDO LOPEZ, MARCO WILFREDO",
      "SAIRE PERALTA, EDWAR ABRIL",
    ),
    (
      "BENAVIDES ROJAS, ALEXANDER JAVIER",
      "DELGADO BASTIDAS, JOSE RAFAEL",
      "ATENCIO TORRES, CARLOS EDUARDO",
    ),
    (
      "BORNAS RIOS, WILLIAM MILTON",
      "BORNAS RIOS, WILLIAM MILTON",
      "CALIENES RODRIGUEZ, RICARDO FABRIZIO",
    ),
    (
      "LAURA HUAMAN, ERASMO JUAN / BEGAZO DELGADO, ROBERTO CARLOS",
      "TITO HUAYAPA, FREDY WILFREDO",
      "TITO HUAYAPA, FREDY WILFREDO",
    ),
    (
      "RODRIGUEZ QUIROZ, MARIA VIRGINIA",
      "BEDOYA BARRIGA, YAAN AGUSTIN",
      "RODRIGUEZ QUIROZ, MARIA VIRGINIA",
    ),
    (
      "SHARHORODSKA , OLHA",
      "SHARHORODSKA , OLHA",
      "APAZA ACEITUNO, RONI GUILLERMO",
    ),
    (
      "CORRALES DELGADO, CARLO JOSE LUIS",
      "ESCOBEDO QUISPE, RICHART SMITH",
      "NIETO VALENCIA, RENE ALONSO",
    ),
    (
      "AEDO LOPEZ, MARCO WILFREDO",
      "SAIRE PERALTA, EDWAR ABRIL",
      "AEDO LOPEZ, MARCO WILFREDO",
    ),
    (
      "ARREDONDO GAMIS, RAUL DEMETRIO",
      "IHUE UMIRE, JORGE ANTONIO",
      "VERA ALCAZAR, MIRYAM MILAGROS",
    ),
    (
      "YTO QUISPE, AMPARO ELIZABETH",
      "LAURA HUAMAN, WILLIAM FREDDY",
      "LAZO ALARCON, ERIKA PATRICIA",
    ),
    (
      "BEDREGAL ALPACA, NORKA NORALI",
      "SAIRE PERALTA, EDWAR ABRIL",
      "SAIRE PERALTA, EDWAR ABRIL",
    ),
    (
      "RODRIGUEZ QUIROZ, MARIA VIRGINIA",
      "LINARES DELGADO, ROLANDO / MORALES MOYA, ADHA",
    ),
    ("BENAVIDES ROJAS, ALEXANDER JAVIER", "APAZA ACEITUNO, RONI GUILLERMO"),
    ("ESCOBEDO QUISPE, RICHART SMITH", "ESCOBEDO QUISPE, RICHART SMITH"),
    (
      "ZUÑIGA CUEVA, JESUS HERACLIO",
      "ZUÑIGA CUEVA, JESUS HERACLIO",
      "ZUÑIGA CUEVA, JESUS HERACLIO",
    ),
    ("CHAHUA CJULA, MIKI EDGAR", "ORBEGOSO PAREDES, KELLY GIULIANA"),
    ("JACOBE AGUIRRE, ROCIO", "RAMOS QUISPE, TERESA"),
    ("RAMIREZ LAZARO, IVAN GREGORIO", "LOPEZ VASQUEZ, KATHERINE DEL ROSARIO"),
    ("HARVEY ARCE, NORMAN PATRICK", "ARROYO PAZ, ANTONIO"),
    ("QUISPE MAMANI, ANTONIA", "QUISPE MAMANI, ANTONIA"),
    (
      "RODRIGUEZ GONZALEZ, PEDRO ALEX",
      "RODRIGUEZ GONZALEZ, PEDRO ALEX",
      "RODRIGUEZ GONZALEZ, PEDRO ALEX",
    ),
    (
      "BENAVIDES ROJAS, ALEXANDER JAVIER",
      "HARVEY ARCE, NORMAN PATRICK",
      "BENAVIDES ROJAS, ALEXANDER JAVIER",
    ),
    ("BORNAS RIOS, WILLIAM MILTON", "CANO MAMANI, EDITH GIOVANNA"),
    (
      "BORNAS RIOS, WILLIAM MILTON",
      "BORNAS RIOS, WILLIAM MILTON",
      "RAMIREZ VALDEZ, OSCAR ALBERTO",
    ),
    (
      "QUILLE VARGAS, SELMA CONCEPCIÓN",
      "QUILLE VARGAS, SELMA CONCEPCIÓN",
      "RONDON CHAMBI, ROMINA LESLIE",
    ),
    (
      "ABARCA FERNANDEZ, ROBERTO CESAR AUGUSTO",
      "ABARCA FERNANDEZ, ROBERTO CESAR AUGUSTO",
    ),
  ]

  section_a = Section(
    course_id=course_a.id,
    label="A",
    schedule="L:1,2;X:1,2,3",
  )
  session.add(section_a)
  await session.flush()

  section_professor = SectionProfessor(
    section_id=section_a.id,
    academic_year=2026,
    professor_name="Ana Pérez",
  )

  session.add(section_professor)
  await session.flush()
