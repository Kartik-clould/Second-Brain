import asyncio

from app.services.generation_service import generate_answer


async def main():

    question = "What are the phases of software development?"

    context = """
    The software development project consists of three phases:

    1. Planning
    2. Development
    3. Testing

    During planning, project requirements are identified.
    During development, the software is designed and implemented.
    During testing, the software is checked for errors.
    """

    answer = await generate_answer(
        question=question,
        context=context
    )

    print("\nGenerated Answer:")
    print(answer)


asyncio.run(main())