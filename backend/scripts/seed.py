from app.models.course import Course
from app.models.study_plan import StudyPlan
from sqlalchemy.ext.asyncio import AsyncSession


async def seed(session: AsyncSession) -> None:
  study_plan = StudyPlan(year=2025)
  session.add(study_plan)
  await session.flush()

  theory_courses_data = [
    ('2501101', 'álgebra lineal', 1, 'A', 4),
    ('2501102', 'estructuras discretas i', 1, 'A', 4),
    ('2501103', 'introducción al desarrollo de software', 1, 'A', 5),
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

  course_lab = CourseLab(course_id=course_a.id)
  session.add(course_lab)
  await session.flush()

  section_a = Section(
    course_id=course_a.id,
    label='A',
    schedule='L:1,2;X:1,2,3',
  )
  session.add(section_a)
  await session.flush()

  section_professor = SectionProfessor(
    section_id=section_a.id,
    academic_year=2025,
    professor_name='Ana Pérez',
  )

  session.add(section_professor)
  await session.flush()
