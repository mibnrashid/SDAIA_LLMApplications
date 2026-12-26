"""open_exam.py — put the theory exam on the site, on Thursday morning and not earlier.

    python tools/open_exam.py            # build, commit and push the exam
    python tools/open_exam.py --close    # take it off again
    python tools/open_exam.py --local    # only build it on this laptop, to look at it

The questions are in tools/assess/exam.py, which is not in git because the
repository is public. The site shows the exam about a minute after the push.
Its content/exam-private.md has all questions with the answers, for Musa.
"""
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILES = ['assessment/questions.js', 'assessment/keys.js', 'index.html']


def run(*cmd):
    print('>', ' '.join(cmd[1:] if cmd[0] == sys.executable else cmd))
    return subprocess.run(cmd, cwd=ROOT).returncode


def main():
    close = '--close' in sys.argv
    if not os.path.exists(os.path.join(ROOT, 'tools', 'assess', 'exam.py')):
        sys.exit('tools/assess/exam.py is not on this computer. It is only on the laptop where the course was built.')
    if run(sys.executable, 'tools/build_assessments.py', *([] if close else ['--open-exam'])) or run(sys.executable, 'tools/build_site.py'):
        sys.exit('Stopped: the build has a problem, nothing was published.')
    if '--local' in sys.argv:
        print('Built on this laptop only.')
        return
    run('git', 'commit', '-m', 'Close the exam' if close else 'Open the theory exam', '--', *FILES)
    if run('git', 'push', 'origin', 'main'):
        sys.exit('NOT PUSHED. Connect to another network (phone hotspot) and run: git push origin main')
    print('Pushed. Wait a minute, then open the exam page and reload it.')


if __name__ == '__main__':
    main()
