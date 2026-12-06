# Static analysis report

Commit: `local-verification`

Python 3.12.14

openjdk version "17.0.21.1" 2026-11-17 LTS
OpenJDK Runtime Environment Zulu17.70+201-CA (build 17.0.21.1+2-LTS)
OpenJDK 64-Bit Server VM Zulu17.70+201-CA (build 17.0.21.1+2-LTS, mixed mode, sharing)

## Black

Command: `black --check --diff src tests vulture_whitelist.py`

Exit code: **0**

~~~text
All done! ✨ 🍰 ✨
19 files would be left unchanged.

~~~

## Flake8

Command: `flake8 src --extend-ignore=CCR001`

Exit code: **0**

No console output.

## Cognitive complexity

Command: `flake8 src --max-cognitive-complexity=7 --select=CCR001`

Exit code: **0**

No console output.

## Pyrefly

Command: `pyrefly check`

Exit code: **0**

~~~text
 INFO Checking project configured at `./pyrefly.toml`
 INFO 0 errors

~~~

## Vulture

Command: `vulture src vulture_whitelist.py`

Exit code: **0**

No console output.

## Bandit

Command: `bandit -r src`

Exit code: **0**

~~~text
[main]	INFO	profile include tests: None
[main]	INFO	profile exclude tests: None
[main]	INFO	cli include tests: None
[main]	INFO	cli exclude tests: None
[main]	INFO	running on Python 3.12.14
Run started:2026-12-06 09:47:56.950619+00:00

Test results:
	No issues identified.

Code scanned:
	Total lines of code: 514
	Total lines skipped (#nosec): 0
	Total potential issues skipped due to specifically being disabled (e.g., #nosec BXXX): 0

Run metrics:
	Total issues (by severity):
		Undefined: 0
		Low: 0
		Medium: 0
		High: 0
	Total issues (by confidence):
		Undefined: 0
		Low: 0
		Medium: 0
		High: 0
Files skipped (0):

~~~

## Pytest

Command: `python -m pytest -q`

Exit code: **0**

~~~text
........................................................................ [ 91%]
.......                                                                  [100%]
79 passed in 5.60s

~~~
