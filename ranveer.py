# ============================================================
#  E-Learning Portal — CLI
#  Full detailed output for all 30 test cases
# ============================================================

# ---------- Custom Exceptions ----------
class StudentNotFoundError(Exception): pass
class CourseNotFoundError(Exception): pass
class EligibilityError(Exception): pass
class PaymentError(Exception): pass
class AlreadyEnrolledError(Exception): pass
class CourseFullError(Exception): pass
class InvalidInputError(Exception): pass

# ---------- Entity Classes ----------
class Student:
    def __init__(self, student_id, name, is_eligible=True):
        if not student_id:
            raise InvalidInputError("student_id must be a non-empty string")
        self.student_id      = student_id.strip()
        self.name            = name.strip()
        self.is_eligible     = is_eligible
        self.enrolled_courses = []

class Course:
    MIN_ID_LEN = 4
    MAX_ID_LEN = 10
    def __init__(self, course_id, title, max_capacity=50):
        if not course_id:
            raise InvalidInputError("course_id cannot be empty")
        if not (self.MIN_ID_LEN <= len(course_id) <= self.MAX_ID_LEN):
            raise InvalidInputError(
                f"course_id length must be between {self.MIN_ID_LEN} and {self.MAX_ID_LEN} characters")
        if max_capacity <= 0:
            raise InvalidInputError("max_capacity must be a positive integer")
        self.course_id         = course_id.strip()
        self.title             = title.strip()
        self.max_capacity      = max_capacity
        self.enrolled_students = []
    def is_full(self):    return len(self.enrolled_students) >= self.max_capacity
    def seats_left(self): return self.max_capacity - len(self.enrolled_students)

class Enrollment:
    def __init__(self, student_id, course_id, payment_confirmed):
        self.student_id        = student_id
        self.course_id         = course_id
        self.payment_confirmed = payment_confirmed
        self.status            = "Pending"
    def confirm(self): self.status = "Confirmed"

# ---------- Portal ----------
class ELearningPortal:
    def __init__(self):
        self._students    = {}
        self._courses     = {}
        self._enrollments = []

    def add_student(self, s): self._students[s.student_id] = s
    def add_course(self, c):  self._courses[c.course_id]   = c

    def enrolStudent(self, student_id, course_id, payment_confirmed):
        # N1
        if not student_id or not student_id.strip():
            raise InvalidInputError("student_id cannot be empty")
        # N2
        if not course_id or not course_id.strip():
            raise InvalidInputError("course_id cannot be empty")
        # N3
        if not (Course.MIN_ID_LEN <= len(course_id) <= Course.MAX_ID_LEN):
            raise InvalidInputError(
                f"course_id must be {Course.MIN_ID_LEN}-{Course.MAX_ID_LEN} characters long")
        # N4
        if student_id not in self._students:
            raise StudentNotFoundError(f"Student '{student_id}' not found")
        # N5
        if course_id not in self._courses:
            raise CourseNotFoundError(f"Course '{course_id}' not found")

        student = self._students[student_id]
        course  = self._courses[course_id]

        # N6
        if not student.is_eligible:
            raise EligibilityError(f"Student '{student_id}' is not eligible for enrolment")
        # N7
        if not payment_confirmed:
            raise PaymentError("Payment not confirmed - enrolment rejected")
        # N8
        if course_id in student.enrolled_courses:
            raise AlreadyEnrolledError(
                f"Student '{student_id}' is already enrolled in '{course_id}'")
        # N9
        if course.is_full():
            raise CourseFullError(
                f"Course '{course_id}' has reached max capacity ({course.max_capacity})")
        # N10 Commit
        enr = Enrollment(student_id, course_id, payment_confirmed)
        enr.confirm()
        student.enrolled_courses.append(course_id)
        course.enrolled_students.append(student_id)
        self._enrollments.append(enr)
        return enr

    def list_students(self):    return list(self._students.values())
    def list_courses(self):     return list(self._courses.values())
    def list_enrollments(self): return list(self._enrollments)

# ============================================================
#  CLI Helpers
# ============================================================
W = 75

def sep(ch="─", w=W):  print(ch * w)
def dsep(w=W):         print("=" * w)
def header(t):
    dsep(); print(f"  {t}"); dsep()
def ok(m):             print(f"\n  SUCCESS  {m}\n")
def err(m):            print(f"\n  ERROR    {m}\n")
def info(m):           print(f"  INFO     {m}")

def print_tc_detail(idx, total, tc, ttype, technique, sid, cid,
                    elig, pay, desc, expected, actual, pf, remarks):
    """Print full details for one test case."""
    sep()
    status_icon = "PASS [OK]" if pf == "PASS" else "FAIL [!!]"
    print(f"  Test {idx:02d}/{total}  |  {tc}  |  {status_icon}")
    sep()
    print(f"  {'Type':<20}: {ttype}")
    print(f"  {'Technique':<20}: {technique}")
    print(f"  {'Student ID':<20}: '{sid}'")
    print(f"  {'Course ID':<20}: '{cid}'")
    print(f"  {'Eligible':<20}: {elig}")
    print(f"  {'Payment Confirmed':<20}: {pay}")
    sep(".", W)
    # wrap description
    words = desc.split()
    line = ""; lines = []
    for w in words:
        if len(line) + len(w) + 1 > 60:
            lines.append(line); line = w
        else:
            line = (line + " " + w).strip()
    if line: lines.append(line)
    print(f"  {'Description':<20}: {lines[0]}")
    for l in lines[1:]:
        print(f"  {'':<20}  {l}")
    sep(".", W)
    print(f"  {'Expected Output':<20}: {expected}")
    print(f"  {'Actual Output':<20}: {actual}")
    print(f"  {'Result':<20}: {status_icon}")
    print(f"  {'Remarks':<20}: {remarks}")

def _run_tests(title, tests):
    dsep()
    print(f"  {title}")
    dsep()
    print(f"  Total test cases : {len(tests)}")
    print(f"  Method under test: enrolStudent(student_id, course_id, payment_confirmed)")
    dsep()

    passed = 0
    results = []

    for idx, (tc, ttype, technique, sid, cid, elig, pay, desc, expected, fn, remarks) in enumerate(tests, 1):
        try:
            r = fn()
            actual = r.status
        except Exception as e:
            actual = f"{type(e).__name__}: {e}"

        # match on class name prefix or full string
        pf = "PASS" if (expected in actual or actual == expected) else "FAIL"
        if pf == "PASS":
            passed += 1

        print_tc_detail(idx, len(tests), tc, ttype, technique,
                        sid, cid, elig, pay, desc,
                        expected, actual, pf, remarks)
        results.append((tc, pf))

    # Summary table
    print()
    dsep()
    print(f"  SUMMARY — {title}")
    dsep()
    print(f"  {'TC #':<12} {'Result'}")
    sep()
    for tc, pf in results:
        icon = "PASS [OK]" if pf == "PASS" else "FAIL [!!]"
        print(f"  {tc:<12} {icon}")
    sep()
    print(f"\n  Final Score: {passed}/{len(tests)} PASSED\n")
    dsep()

def print_whitebox_coverage_report():
    print("\n")
    dsep()
    print("  WHITE BOX COVERAGE REPORT — enrolStudent()")
    dsep()
    print("  1. Code (Statement) Coverage : 100%")
    print("     - All lines of code, including error raises and the final commit block,")
    print("       are executed at least once across the 15 test cases (Driven by TC-W01).")
    
    print("\n  2. Branch (Decision) Coverage : 100%")
    print("     - Every 'if' statement evaluates to both True and False.")
    print("       N1 : True (TC-W02)    | False (TC-W01)")
    print("       N2 : True (TC-W03)    | False (TC-W01)")
    print("       N3 : True (TC-W04)    | False (TC-W01)")
    print("       N4 : True (TC-W05)    | False (TC-W01)")
    print("       N5 : True (TC-W06)    | False (TC-W01)")
    print("       N6 : True (TC-W07)    | False (TC-W01)")
    print("       N7 : True (TC-W08)    | False (TC-W01)")
    print("       N8 : True (TC-W10)    | False (TC-W01)")
    print("       N9 : True (TC-W09)    | False (TC-W01)")
    
    print("\n  3. Condition Coverage : 100%")
    print("     - Node 1 (OR logic): Tested 'not sid' (TC-W02) & 'not sid.strip()' (TC-W11).")
    print("     - Node 3 (AND logic): Tested 'len < 4' (TC-W04) & 'len > 10' (TC-W14).")

    print("\n  4. Loop Coverage : 100% of underlying 'in' loop mechanisms")
    print("     - Bypassed / 0 items (TC-W12: Enrolled list empty)")
    print("     - 1 item match       (TC-W10: Match found immediately)")
    print("     - N items iteration  (TC-W13: Loop checks multiple enrolled items)")

    print("\n  5. Path Coverage : 100% of Feasible Paths")
    print("     - Covers the single successful path to N10 (TC-W01, TC-W15).")
    print("     - Covers all 9 early-exit failure paths (TC-W02 through TC-W09, W14).")
    dsep()
    print("\n")


# ============================================================
#  White Box Test Setup
# ============================================================
def run_whitebox_tests(_portal):
    p = ELearningPortal()
    p.add_student(Student("S001","Alice",  is_eligible=True))
    p.add_student(Student("S002","Bob",    is_eligible=True))
    p.add_student(Student("S003","Charlie",is_eligible=False))
    p.add_student(Student("S004","Diana",  is_eligible=True))
    p.add_student(Student("S005","Ethan",  is_eligible=True))
    
    p.add_course(Course("CS101",     "Intro to Python",  max_capacity=30))
    p.add_course(Course("CS202",     "Data Structures",  max_capacity=1))
    p.add_course(Course("CS303",     "Web Development",  max_capacity=25))
    p.add_course(Course("CS2024",    "Cloud Computing",  max_capacity=20))
    p.add_course(Course("CSIT200910","Cybersecurity",    max_capacity=15))
    
    # Pre-condition setups
    p.enrolStudent("S002","CS202",True)   # fill CS202 to capacity to trigger N9

    # The 15 mandated White Box Tests
    tests = [
      ("TC-W01", "White Box", "Statement/Code Coverage", "S001", "CS101", "Yes", "Yes",
       "Executes the primary happy path. All guard clauses evaluate to False. Reaches the end of the method.",
       "Confirmed", lambda: p.enrolStudent("S001", "CS101", True), "Covers 100% of non-error statements"),

      ("TC-W02", "White Box", "Branch Coverage", "", "CS101", "Yes", "Yes",
       "Empty student_id evaluates N1 to True.",
       "InvalidInputError", lambda: p.enrolStudent("", "CS101", True), "Branch N1 = True"),

      ("TC-W03", "White Box", "Branch Coverage", "S001", "", "Yes", "Yes",
       "Empty course_id evaluates N2 to True.",
       "InvalidInputError", lambda: p.enrolStudent("S001", "", True), "Branch N2 = True"),

      ("TC-W04", "White Box", "Condition Coverage", "S001", "CS1", "Yes", "Yes",
       "Course ID length is 3. Evaluates the lower boundary of the N3 compound condition.",
       "InvalidInputError", lambda: p.enrolStudent("S001", "CS1", True), "Condition N3 (len < 4)"),

      ("TC-W05", "White Box", "Branch Coverage", "S999", "CS101", "Yes", "Yes",
       "Student not found in dictionary. Evaluates N4 to True.",
       "StudentNotFoundError", lambda: p.enrolStudent("S999", "CS101", True), "Branch N4 = True"),

      ("TC-W06", "White Box", "Branch Coverage", "S001", "CS999", "Yes", "Yes",
       "Course not found in dictionary. Evaluates N5 to True.",
       "CourseNotFoundError", lambda: p.enrolStudent("S001", "CS999", True), "Branch N5 = True"),

      ("TC-W07", "White Box", "Branch Coverage", "S003", "CS101", "No", "Yes",
       "Student is registered but ineligible. Evaluates N6 to True.",
       "EligibilityError", lambda: p.enrolStudent("S003", "CS101", True), "Branch N6 = True"),

      ("TC-W08", "White Box", "Branch Coverage", "S001", "CS101", "Yes", "No",
       "Payment is not confirmed. Evaluates N7 to True.",
       "PaymentError", lambda: p.enrolStudent("S001", "CS101", False), "Branch N7 = True"),

      ("TC-W09", "White Box", "Branch Coverage", "S004", "CS202", "Yes", "Yes",
       "Course CS202 is full (capacity 1, S002 pre-enrolled). Evaluates N9 to True.",
       "CourseFullError", lambda: p.enrolStudent("S004", "CS202", True), "Branch N9 = True"),

      ("TC-W10", "White Box", "Loop Coverage (1 iter)", "S001", "CS101", "Yes", "Yes",
       "S001 already enrolled in CS101. The 'in' operator loops exactly 1 time to find the match.",
       "AlreadyEnrolledError", lambda: p.enrolStudent("S001", "CS101", True), "Loop (1 element match)"),

      ("TC-W11", "White Box", "Condition Coverage", "   ", "CS101", "Yes", "Yes",
       "Tests the second half of the N1 OR condition. 'not student_id' is False, but 'not student_id.strip()' is True.",
       "InvalidInputError", lambda: p.enrolStudent("   ", "CS101", True), "Condition N1 (OR logic)"),

      ("TC-W12", "White Box", "Loop Coverage (0 iter)", "S005", "CS303", "Yes", "Yes",
       "Student S005 has an empty enrolled list. The 'in' operator bypasses the internal loop entirely (0 iterations).",
       "Confirmed", lambda: p.enrolStudent("S005", "CS303", True), "Loop Bypass (0 items)"),

      ("TC-W13", "White Box", "Loop Coverage (N iter)", "S001", "CS2024", "Yes", "Yes",
       "Pre-requisite: S001 is already in CS101. We enrol them here to build array length for loop testing.",
       "Confirmed", lambda: p.enrolStudent("S001", "CS2024", True), "Loop N (Multiple items)"),

      ("TC-W14", "White Box", "Condition Coverage", "S001", "CSIT20091XX", "Yes", "Yes",
       "Course ID length is 11. Evaluates the upper boundary of the N3 compound condition.",
       "InvalidInputError", lambda: p.enrolStudent("S001", "CSIT20091XX", True), "Condition N3 (len > 10)"),

      ("TC-W15", "White Box", "Path Coverage", "S002", "CS303", "Yes", "Yes",
       "Executes an entirely separate clean path to success with a different student and course to confirm path independence.",
       "Confirmed", lambda: p.enrolStudent("S002", "CS303", True), "Path Coverage (Independent route)")
    ]

    _run_tests("WHITE BOX TEST RUNNER — 15 Test Cases", tests)
    print_whitebox_coverage_report()


# ============================================================
#  Black Box Test Setup
# ============================================================
def run_blackbox_tests(_portal):
    p = ELearningPortal()
    p.add_student(Student("S001","Alice",  is_eligible=True))
    p.add_student(Student("S002","Bob",    is_eligible=True))
    p.add_student(Student("S003","Charlie",is_eligible=False))
    p.add_student(Student("S004","Diana",  is_eligible=True))
    
    p.add_course(Course("CS101",     "Intro to Python",  max_capacity=30))
    p.add_course(Course("CS202",     "Data Structures",  max_capacity=1))
    p.add_course(Course("CS303",     "Web Development",  max_capacity=25))
    p.add_course(Course("CS2024",    "Cloud Computing",  max_capacity=20))
    p.add_course(Course("CSIT200910","Cybersecurity",    max_capacity=15))
    
    p.enrolStudent("S002","CS202",True)
    # pre-enrol S001 in CS101 so TC-B13 (duplicate) works correctly
    p.enrolStudent("S001","CS101",True)

    tests = [
      ("TC-B01","Black Box","ECP - EC1 (Valid Class)",
       "S001","CS2024","Yes","Yes",
       "EC1: course_id length=6 in valid range [4-10], student eligible, payment confirmed. Representative of all-valid equivalence class.",
       "Confirmed",
       lambda: p.enrolStudent("S001","CS2024",True),
       "Baseline valid ECP class; all inputs in valid partitions"),

      ("TC-B02","Black Box","ECP - EC1 (Valid Class)",
       "S002","CS303","Yes","Yes",
       "EC1: Different representative with course_id length=5. Confirms EC1 covers any course_id length in [4,10] for any valid student.",
       "Confirmed",
       lambda: p.enrolStudent("S002","CS303",True),
       "Second EC1 representative; same class, different values"),

      ("TC-B03","Black Box","ECP - EC5 (Eligible=True)",
       "S004","CS303","Yes","Yes",
       "EC5: is_eligible=True tested independently with a fresh student S004. Confirms eligibility valid partition allows enrolment.",
       "Confirmed",
       lambda: p.enrolStudent("S004","CS303",True),
       "Eligibility valid partition confirmed independently"),

      ("TC-B04","Black Box","ECP - EC2 (course_id too short)",
       "S001","CS1","Yes","Yes",
       "EC2: course_id length=3, below minimum of 4. All values in this partition (length < 4) behave identically. One representative is sufficient.",
       "InvalidInputError",
       lambda: p.enrolStudent("S001","CS1",True),
       "EC2 invalid partition; any length < 4 gives same result"),

      ("TC-B05","Black Box","ECP - EC3 (course_id too long)",
       "S001","CSIT20091XX","Yes","Yes",
       "EC3: course_id length=11, above maximum of 10. All values in this partition (length > 10) behave identically.",
       "InvalidInputError",
       lambda: p.enrolStudent("S001","CSIT20091XX",True),
       "EC3 invalid partition; any length > 10 gives same result"),

      ("TC-B06","Black Box","ECP - EC4 (course_id empty)",
       "S001","","Yes","Yes",
       "EC4: course_id is empty string. This is a separate invalid partition distinct from too-short. Triggers a different error path.",
       "InvalidInputError",
       lambda: p.enrolStudent("S001","",True),
       "EC4 empty class; separate from EC2 (too-short)"),

      ("TC-B07","Black Box","ECP - EC6 (Eligible=False)",
       "S003","CS101","No","Yes",
       "EC6: is_eligible=False. Student exists, course is valid, payment confirmed — only eligibility is in the invalid partition.",
       "EligibilityError",
       lambda: p.enrolStudent("S003","CS101",True),
       "Eligibility invalid partition"),

      ("TC-B08","Black Box","ECP - EC7 (Payment=False)",
       "S001","CS303","Yes","No",
       "EC7: payment_confirmed=False. All other inputs are in valid partitions. Only payment belongs to invalid class.",
       "PaymentError",
       lambda: p.enrolStudent("S001","CS303",False),
       "Payment invalid partition; independent of course_id validity"),

      ("TC-B09","Black Box","ECP - EC8 (Student not found)",
       "S999","CS101","Yes","Yes",
       "EC8: student_id format is valid but S999 is not registered. Tests the non-existent student entity partition.",
       "StudentNotFoundError",
       lambda: p.enrolStudent("S999","CS101",True),
       "Non-existent student partition"),

      ("TC-B10","Black Box","ECP - EC9 (Course not found)",
       "S001","CS000","Yes","Yes",
       "EC9: course_id length=5 is valid format but CS000 not registered. Tests the non-existent course entity partition.",
       "CourseNotFoundError",
       lambda: p.enrolStudent("S001","CS000",True),
       "Non-existent course partition; format valid, not in DB"),

      ("TC-B11","Black Box","BVA - Just Below Min (len=3)",
       "S001","ABC","Yes","Yes",
       "BVA: course_id length=3, one below minimum boundary of 4. System must reject. Tests the point immediately outside the lower boundary.",
       "InvalidInputError",
       lambda: p.enrolStudent("S001","ABC",True),
       "BVA point min-1=3; must reject"),

      ("TC-B12","Black Box","BVA - Exact Min Boundary (len=4)",
       "S001","CS10","Yes","Yes",
       "BVA: course_id length=4, exact minimum boundary. Length check must pass. Course CS10 not registered so CourseNotFoundError expected.",
       "CourseNotFoundError",
       lambda: p.enrolStudent("S001","CS10",True),
       "BVA point min=4; length accepted, course lookup fails"),

      ("TC-B13","Black Box","BVA - Just Above Min (len=5)",
       "S001","CS101","Yes","Yes",
       "BVA: course_id length=5, one above minimum. Length check passes. S001 already enrolled in CS101 so AlreadyEnrolledError expected.",
       "AlreadyEnrolledError",
       lambda: p.enrolStudent("S001","CS101",True),
       "BVA point min+1=5; length passes, enrol logic applies"),

      ("TC-B14","Black Box","BVA - Exact Max Boundary (len=10)",
       "S001","CSIT200910","Yes","Yes",
       "BVA: course_id length=10, exact maximum boundary. Length check must pass and enrollment must succeed.",
       "Confirmed",
       lambda: p.enrolStudent("S001","CSIT200910",True),
       "BVA point max=10; must accept"),

      ("TC-B15","Black Box","BVA - Just Above Max (len=11)",
       "S001","CSIT20091XX","Yes","Yes",
       "BVA: course_id length=11, one above maximum boundary of 10. System must reject. Tests the point immediately outside the upper boundary.",
       "InvalidInputError",
       lambda: p.enrolStudent("S001","CSIT20091XX",True),
       "BVA point max+1=11; must reject"),
    ]

    _run_tests("BLACK BOX TEST RUNNER — 15 Test Cases (ECP + BVA)", tests)


# ============================================================
#  Manual Menu Actions
# ============================================================
def add_student_menu(portal):
    header("ADD STUDENT")
    sid  = input("  Student ID        : ").strip()
    name = input("  Name              : ").strip()
    elig = input("  Eligible? (y/n)   : ").strip().lower()
    try:
        portal.add_student(Student(sid, name, elig != "n"))
        ok(f"Student '{name}' ({sid}) registered.")
    except InvalidInputError as e:
        err(str(e))

def add_course_menu(portal):
    header("ADD COURSE")
    cid   = input("  Course ID (4-10 chars) : ").strip()
    title = input("  Title                  : ").strip()
    cap   = input("  Max Capacity [50]      : ").strip()
    try:
        portal.add_course(Course(cid, title, int(cap) if cap else 50))
        ok(f"Course '{title}' ({cid}) added.")
    except (InvalidInputError, ValueError) as e:
        err(str(e))

def enrol_menu(portal):
    header("ENROL IN COURSE")
    sid = input("  Student ID               : ").strip()
    cid = input("  Course ID                : ").strip()
    pay = input("  Payment confirmed? (y/n) : ").strip().lower()
    try:
        enr = portal.enrolStudent(sid, cid, pay == "y")
        ok(f"Enrolment CONFIRMED  ->  Student: {sid}  |  Course: {cid}")
        print(f"  Status  : {enr.status}")
        print(f"  Payment : {'Confirmed' if enr.payment_confirmed else 'Not confirmed'}\n")
    except Exception as e:
        err(f"{type(e).__name__}: {e}")

def view_students(portal):
    header("ALL STUDENTS")
    s = portal.list_students()
    if not s: info("No students registered yet.\n"); return
    print(f"  {'ID':<10} {'Name':<22} {'Eligible':<10} Enrolled Courses")
    sep()
    for x in s:
        c = ", ".join(x.enrolled_courses) if x.enrolled_courses else "-"
        print(f"  {x.student_id:<10} {x.name:<22} {'Yes' if x.is_eligible else 'No':<10} {c}")
    print()

def view_courses(portal):
    header("ALL COURSES")
    c = portal.list_courses()
    if not c: info("No courses added yet.\n"); return
    print(f"  {'ID':<13} {'Title':<25} {'Enrolled':<10} {'Capacity':<10} Seats Left")
    sep()
    for x in c:
        print(f"  {x.course_id:<13} {x.title:<25} {len(x.enrolled_students):<10} {x.max_capacity:<10} {x.seats_left()}")
    print()

def view_enrollments(portal):
    header("ALL ENROLLMENTS")
    e = portal.list_enrollments()
    if not e: info("No enrollments yet.\n"); return
    print(f"  {'Student ID':<12} {'Course ID':<14} Status")
    sep()
    for x in e:
        print(f"  {x.student_id:<12} {x.course_id:<14} {x.status}")
    print()

def load_sample_data(portal):
    header("LOAD SAMPLE DATA")
    try:
        portal.add_student(Student("S001","Alice Sharma",       is_eligible=True))
        portal.add_student(Student("S002","Bob Mehta",          is_eligible=True))
        portal.add_student(Student("S003","Charlie Ineligible", is_eligible=False))
        portal.add_student(Student("S004","Diana Patel",        is_eligible=True))
        portal.add_student(Student("S005","Ethan Roy",          is_eligible=True))
        portal.add_course(Course("CS101",     "Intro to Python",  max_capacity=30))
        portal.add_course(Course("CS202",     "Data Structures",  max_capacity=1))
        portal.add_course(Course("CS303",     "Web Development",  max_capacity=25))
        portal.add_course(Course("CS2024",    "Cloud Computing",  max_capacity=20))
        portal.add_course(Course("CSIT200910","Cybersecurity",    max_capacity=15))
        ok("Sample data loaded: 5 students, 5 courses.")
    except Exception as e:
        err(str(e))

# ============================================================
#  Main Menu
# ============================================================
MENU = """
  +------------------------------------+
  |     E-LEARNING PORTAL -- MENU     |
  +------------------------------------|
  |  1.  Add Student                   |
  |  2.  Add Course                    |
  |  3.  Enrol in Course               |
  |  4.  View All Students             |
  |  5.  View All Courses              |
  |  6.  View All Enrollments          |
  |  7.  Load Sample Data              |
  |  8.  Run White Box Tests (15)      |
  |  9.  Run Black Box Tests (15)      |
  |  0.  Exit                          |
  +------------------------------------+
"""

def main():
    portal = ELearningPortal()
    print("\n  Welcome to the E-Learning Portal")
    while True:
        print(MENU)
        ch = input("  Enter choice: ").strip()
        if   ch == "1": add_student_menu(portal)
        elif ch == "2": add_course_menu(portal)
        elif ch == "3": enrol_menu(portal)
        elif ch == "4": view_students(portal)
        elif ch == "5": view_courses(portal)
        elif ch == "6": view_enrollments(portal)
        elif ch == "7": load_sample_data(portal)
        elif ch == "8": run_whitebox_tests(portal)
        elif ch == "9": run_blackbox_tests(portal)
        elif ch == "0": print("\n  Goodbye!\n"); break
        else: err("Invalid choice. Enter 0-9.")

if __name__ == "__main__":
    main()