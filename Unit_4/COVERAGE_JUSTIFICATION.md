# Unit 4: Diagnostics & Test Coverage Justification
​
**Student Name:** Leandro Rizzi
**Stack:** Python
**Repository:** https://github.com/Lean2004/cross-func.git
​
## Part 1. Suite execution triage
| Test | Observed over N runs (e.g. 10/10 passed, 6/10 passed) | Status in the Allure report | Root cause category | Evidence (run, step, screenshot) | Action taken or proposed |
| :--- | :--- | :--- | :--- | :--- | :--- |
| TC1 | 0/10 | Failed | Human Error | Password does not reach all requirements | Use different password |
| TC2 | 10/10 | Passed | - | - | - |
| TC3 | 0/10 | Broken | Human Error | Button is miswritten | Fix the typo |
| TC4 | 0/10 | Failed | Human Error | Time is gonna pass, setting expected time at 00:00:00 is non-functional | Use expect to check if the value when opening the app is 00:00:00
​
## Part 2. Testing pyramid (TC2)
TC2 passes, but it takes a significant part of the suite's execution time.
1. Why can a passing test like this still be an anti-pattern, even though it matches the specification?
- It covers too much, in this case it would be a UI test. It needs to go through every possibility.

2. How would you distribute its checks across the testing pyramid to keep 100% requirements coverage and reduce execution time?
   - Unit / component layer: what moves here and why?
   - API layer: what should be checked here?
   - UI layer: how many checks (negative and positive) remain, and which?

   I didn't fully understand the question, since I wouldn't really move the layers in this case, but divide the specific case that's the issue. If we need to test for 10 different domain variant, we can use a different domain variant on each test case and add an assertion to them. This way, the only slow down would be the extra line of code in all other test cases, and the specific test case would be faster because it would have less domains to check.
​
## Part 3. Requirements coverage
For each test, compare the steps of its specification (from the MCP server) with what the test code actually verifies. Is every step verified? List every step that no test verifies, and explain what you would do about it.

The first three TCs manage their steps pretty well, checking everything required. TC3 has the typo which tecnically means it didn't test what it should but a slightly misswritten alternative.

TC4 does not follow the steps, since the first step should be "Watch the timer for several seconds" and the testcase does not wait that long