"""`python -m invasion` and the `alien-invasion` command.

    alien-invasion                 play
    alien-invasion --seed 1234     play a repeatable run
"""
import asyncio

from invasion.app import main


def run():
    asyncio.run(main())


if __name__ == "__main__":
    run()
