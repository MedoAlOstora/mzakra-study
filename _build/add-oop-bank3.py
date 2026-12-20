#!/usr/bin/env python3
"""OOP question bank 3 (Drive «Q-bank 3.pdf») published as a quiz, no leaderboard.

The PDF is 4 pages, 35 items: 25 four-option MCQs and 10 True/False items, no
answer key printed. Questions, their code and their option order are kept
exactly as printed; the correct option is the one the subject's own material
supports. True/False items are published as two-choice items at 0.5 marks, the
same way the site publishes every true/false item.

The second bank («Q-bank 2.pdf», final-02) becomes a quiz too: scope 'quiz'
removes the leaderboard link and moves it out of the exams list.
"""
import json
import sys

CONTENT = '/tmp/site/assets/js/content.js'
SUBJECT = 'oop'
BANK_ID = 'final-04'

Q = []


def q(ar, en, car, cen, correct, ear, een, marks=1, code=None):
    if code:
        block = '\n```csharp\n' + code.strip('\n') + '\n```'
        ar = ar + block
        en = en + block
    Q.append({'ar': ar, 'en': en, 'car': car, 'cen': cen,
              'correct': correct, 'ear': ear, 'een': een, 'marks': marks})


def tf(ar, en, correct, ear, een):
    q(ar, en, ['صح', 'غلط'], ['True', 'False'], correct, ear, een, marks=0.5)


# ---------------------------------------------------------------- MCQs 1-25
q('أي علاقة بين الاتنين دي أفضل تمثيل لها بالوراثة؟',
  'Which relationship is best modeled by inheritance?',
  ['قسم ومقرر دراسي', 'مدير وموظف', 'عربية وموتور', 'طالب وعنوان سكن'],
  ['Department and Course', 'Manager and Employee', 'Car and Engine', 'Student and Address'],
  1,
  'المدير موظف: علاقة is-a، وهي اللي الوراثة بتعبّر عنها. الباقي has-a أو مفيش علاقة.',
  'A manager is an employee: an is-a relationship, which is what inheritance models. The others are has-a.')

q('أي تعريف يخلّي Student كلاس مشتق من Person؟',
  'Which declaration makes Student a derived class of Person?',
  ['class Person : Student { }', 'class Student implements Person { }',
   'class Student : Person { }', 'class Student extends Person { }'],
  ['class Person : Student { }', 'class Student implements Person { }',
   'class Student : Person { }', 'class Student extends Person { }'],
  2,
  'في C# الوراثة بالنقطتين: المشتق : الأساس.',
  'In C#, inheritance is written with the colon: derived : base.')

q('إيه اللي هيطبعه الكود ده؟',
  'What does this code print?',
  ['خطأ في الترجمة', 'Mona', '8Mona', 'Mona8'],
  ['Compilation error', 'Mona', '8Mona', 'Mona8'],
  3,
  'Name جاي من Person و Id من Student، والجمع بيطبع Name الأول: Mona8.',
  'Name comes from Person and Id from Student, and the join prints Name first: Mona8.',
  code='''class Person { public string Name = "Mona"; }
class Student : Person { public int Id = 8; }
// In Main
Student s = new Student();
Console.Write(s.Name + s.Id);''')

q('أي عضو الـ Student نفسه اللي ضافه؟',
  'Which member is introduced by Student itself?',
  ['Name', 'Age', 'الحقول التلاتة', 'Gpa'],
  ['Name', 'Age', 'All three fields', 'Gpa'],
  3,
  'Name و Age متعرّفين في Person؛ Student ضاف Gpa بس.',
  'Name and Age are declared in Person; Student adds only Gpa.',
  code='''class Person { public string Name; public int Age; }
class Student : Person { public double Gpa; }''')

q('أي معدّل (modifier) يسمح للكلاس المشتق يقرأ الحقل مباشرة ويمنعه عن كود غريب في Main؟',
  'Which modifier lets a derived class access a field directly while keeping it inaccessible to unrelated code in Main?',
  ['private', 'sealed', 'public', 'protected'],
  ['private', 'sealed', 'public', 'protected'],
  3,
  'protected متاح للكلاس نفسه وللمشتق منه، ومش متاح من برّه.',
  'protected is reachable inside the class and its subclasses, not from outside.')

q('أي تعبير صحيح جوّه Program.Main غير مرتبط بالكلاس بعد Student s = new Student();؟',
  'Which expression is valid in an unrelated Program.Main after Student s = new Student();?',
  ['s.age', 's.Level', 's.id', 's.id + s.age'],
  ['s.age', 's.Level', 's.id', 's.id + s.age'],
  1,
  'age محمي (protected) و id خاص (private)، فمش متاحين من برّه؛ Level بس هو الـ public.',
  'age is protected and id is private, so neither is reachable from outside; only Level is public.',
  code='''class Person { private int id; protected int age; }
class Student : Person { public int Level = 2; }''')

q('كلاس الأساس بيتحقق من أي تغيير في الرصيد. إزاي الكلاس المشتق يعيد استخدام التحقق ده؟',
  'A base class validates all changes to a balance. How can a derived class reuse this validation?',
  ['يعرّف حقل رصيد تاني', 'ينسخ الحقل في كل كلاس فرعي',
   'يخلّي الحقل الأصلي public', 'ينادي method محمية (protected) بتعمل التحقق'],
  ['Declare a second balance field', 'Copy the field into every subclass',
   'Make the original field public', 'Call a protected method that validates changes'],
  3,
  'إعادة الاستخدام بتحصل بمنادي method محمية، من غير ما نفتح الحقل لكل الكود.',
  'Reuse comes from calling a protected method, without exposing the field to all code.')

q('إيه اللي هيطبع لما Main تنفّذ new B();؟',
  'What is printed when Main executes new B();?',
  ['AB', 'BA', 'B', 'A'],
  ['AB', 'BA', 'B', 'A'],
  0,
  'constructor الأساس بيشتغل الأول فيطبع A، وبعده constructor المشتق بيطبع B.',
  'The base constructor runs first and prints A, then the derived one prints B.',
  code='''class A { public A() { Console.Write("A"); } }
class B : A { public B() { Console.Write("B"); } }''')

q('ليه التعريف ده مش هيترجم؟',
  'Why does the following declaration fail to compile?',
  ['B مينفعش يكون ليه constructor', 'B لازم يعرّف حقل int',
   'A لازم يكون abstract', 'A مفيهوش constructor بدون باراميتر'],
  ['B cannot have a constructor', 'B must declare an int field',
   'A must be abstract', 'A has no parameterless constructor'],
  3,
  'constructor المشتق بينادي الأساس من غير باراميترات، والأساس مفيهوش واحد زي ده.',
  'The derived constructor calls a parameterless base constructor, and A has none.',
  code='''class A { public A(int x) { } }
class B : A { public B() { } }''')

q('إيه اللي هيطبع لما Main تنفّذ new B(4);؟',
  'What is printed when Main executes new B(4);?',
  ['54', '45', '55', '44'],
  ['54', '45', '55', '44'],
  0,
  'base(x + 1) بتطبع 5 الأول، وبعدها جسم B بيطبع 4، فالنتيجة 54.',
  'base(x + 1) prints 5 first, then B prints 4, so the output is 54.',
  code='''class A { public A(int x) { Console.Write(x); } }
class B : A
{
    public B(int x) : base(x + 1) { Console.Write(x); }
}''')

q('Student و Teacher الاتنين مشتقين مباشرة من Person. النمط ده اسمه إيه؟',
  'Student and Teacher both directly derive from Person. Which pattern describes the two branches together?',
  ['وراثة متعددة للكلاسات', 'وراثة هرمية', 'تركيب (composition)', 'وراثة متعددة المستويات'],
  ['Multiple class inheritance', 'Hierarchical inheritance', 'Composition', 'Multilevel inheritance'],
  1,
  'أساس واحد وله أكتر من فرع مباشر = وراثة هرمية.',
  'One base with several direct branches is hierarchical inheritance.')

q('بافتراض إن A و B كلاسين مالهمش علاقة ببعض، ليه التعريف ده غير صحيح في C#؟',
  'Assume A and B are unrelated classes. Why is this declaration invalid in C#?',
  ['C لازم يكون sealed', 'C ليه كلاسين أساس مباشرين',
   'A و B لازم يكون ليهم نفس الـ constructors', 'C محتاج حقل'],
  ['C must be sealed', 'C has two direct base classes',
   'A and B need identical constructors', 'C needs a field'],
  1,
  'C# مابتسمحش بوراثة أكتر من كلاس أساس واحد.',
  'C# does not allow more than one direct base class.',
  code='class C : A, B { }')

q('إيه اللي هيطبعه الكود ده؟',
  'What does this code print?',
  ['A', 'BA', 'AB', 'B'],
  ['A', 'BA', 'AB', 'B'],
  2,
  'base.Show() بتطبع A الأول، وبعدها B بتطبع B، فالنتيجة AB.',
  'base.Show() prints A first, then B prints B, so the output is AB.',
  code='''class A { public void Show() { Console.Write("A"); } }
class B : A
{
    public void Run() { base.Show(); Console.Write("B"); }
}
// In Main
new B().Run();''')

q('أي سطر تعريف صحيح لـ abstract method جوّه كلاس abstract؟',
  'Which line is a valid abstract method declaration inside an abstract class?',
  ['public abstract double Area();', 'public abstract double Area() { return 0; }',
   'public abstract Area(double);', 'public virtual double Area();'],
  ['public abstract double Area();', 'public abstract double Area() { return 0; }',
   'public abstract Area(double);', 'public virtual double Area();'],
  0,
  'الـ abstract method بتتكتب بفاصلة منقوطة وبدون جسم، وبنوع إرجاع.',
  'An abstract method ends with a semicolon, has no body, and still declares a return type.')

q('أي سطر مش هيترجم بالتعريفات دي؟',
  'Which statement fails to compile given these declarations?',
  ['Shape s = new Shape();', 'Circle c = new Circle();', 'Shape s = new Circle();', 'Shape s = null;'],
  ['Shape s = new Shape();', 'Circle c = new Circle();', 'Shape s = new Circle();', 'Shape s = null;'],
  0,
  'مينفعش نعمل كائن من كلاس abstract، لكن مرجع من نوعه يقدر يشير لكائن مشتق.',
  'You cannot instantiate an abstract class, though a reference of its type can point to a derived object.',
  code='''abstract class Shape { }
class Circle : Shape { }''')

q('إيه اللي لازم يتغير عشان B تسيب Run من غير تنفيذ؟',
  'What must change if B is to leave Run unimplemented?',
  ['تخلّي B sealed', 'تخلّي B public', 'تخلّي B abstract', 'تضيف constructor عام B()'],
  ['Declare B sealed', 'Make B public', 'Declare B abstract', 'Add a public B() constructor'],
  2,
  'الكلاس اللي بيسيب abstract method من غير تنفيذ لازم يكون هو نفسه abstract.',
  'A class that leaves an abstract method unimplemented must itself be abstract.',
  code='''abstract class A { public abstract void Run(); }
class B : A { }''')

q('القيمة النهائية لـ total كام؟',
  'What is the final value of total?',
  ['11', '15', '18', '12'],
  ['11', '15', '18', '12'],
  1,
  '4 + 7 + 4 = 15، والاستدعاء بيتحدد بالكائن الفعلي وقت التشغيل.',
  '4 + 7 + 4 = 15; the call resolves to the actual object at run time.',
  code='''abstract class S { public abstract int Area(); }
class A : S { public override int Area() => 4; }
class B : S { public override int Area() => 7; }
// In Main
S[] items = { new A(), new B(), new A() };
int total = 0;
foreach (S item in items) total += item.Area();''')

q('إيه اللي هيطبعه الكود ده؟',
  'What does this code print?',
  ['خطأ في الترجمة', '0', '1', '6'],
  ['Compilation error', '0', '1', '6'],
  3,
  'B ماعملتش override، فبتاخد القيمة الافتراضية 6 من A.',
  'B does not override Value, so it inherits the default 6 from A.',
  code='''abstract class A { public virtual int Value() => 6; }
class B : A { }
// In Main
Console.Write(new B().Value());''')

q('إيه اللي هيطبع لما Main تنفّذ new Student();؟',
  'What is printed when Main executes new Student();?',
  ['2', '2Ali', 'Ali2', 'خطأ في الترجمة'],
  ['2', '2Ali', 'Ali2', 'Compilation error'],
  2,
  'constructor الأساس بيطبع Ali الأول، وبعدها جسم Student بيطبع 2.',
  'The base constructor prints Ali first, then the Student body prints 2.',
  code='''abstract class Person
{
    protected Person(string n) { Console.Write(n); }
}
class Student : Person
{
    public Student() : base("Ali") { Console.Write(2); }
}''')

q('إيه اللي هيطبعه الكود ده؟',
  'What does this code print?',
  ['8', '25', '200', '33'],
  ['8', '25', '200', '33'],
  2,
  '8 × 25 = 200، والـ override بيتنفّذ من خلال مرجع الأساس.',
  '8 x 25 = 200, and the override runs through the base reference.',
  code='''abstract class Employee { public abstract int Pay(); }
class Hourly : Employee
{
    public override int Pay() => 8 * 25;
}
// In Main
Employee e = new Hourly();
Console.Write(e.Pay());''')

q('تقرير وبوليصة شحن الاتنين محتاجين طباعة، وكل واحد في هرمية كلاسات مختلفة. أي تصميم أنسب؟',
  'A report and a shipping label both need printing, but have unrelated class hierarchies. Which design fits best?',
  ['الاتنين يعملوا implement لـ IPrintable', 'الاتنين يورثوا من كلاس sealed',
   'التقرير يورث من Label', 'Label يورث من Report'],
  ['Both implement IPrintable', 'Both derive from a sealed class',
   'Report derives from Label', 'Label derives from Report'],
  0,
  'الواجهة بتدي عقد مشترك من غير ما نجبر الكلاسين على هرمية واحدة.',
  'An interface gives a shared contract without forcing one hierarchy.')

q('أي تعريف بيعمل عقد interface بسيط لـ Print بدون باراميتر؟',
  'Which declaration defines a basic interface contract for a parameterless Print method?',
  ['interface IPrintable { void Print(); }', 'abstract IPrintable { void Print(); }',
   'class IPrintable { void Print(); }', 'interface IPrintable { Print(); }'],
  ['interface IPrintable { void Print(); }', 'abstract IPrintable { void Print(); }',
   'class IPrintable { void Print(); }', 'interface IPrintable { Print(); }'],
  0,
  'الواجهة بتتكتب بالكلمة interface وجوّاها تعريفات بنوع إرجاع وبدون جسم.',
  'An interface is declared with the interface keyword and holds signatures with a return type and no body.')

q('أي method بتعمل تنفيذ ضمني (implicit) للواجهة دي جوّه كلاس؟',
  'Which method implicitly implements this interface in a class?',
  ['private void Print() { }', 'public void Print() { }', 'public int Print() => 1;', 'public void Print(int n) { }'],
  ['private void Print() { }', 'public void Print() { }', 'public int Print() => 1;', 'public void Print(int n) { }'],
  1,
  'التنفيذ الضمني لازم يكون public وبنفس الاسم والباراميتر ونوع الإرجاع.',
  'An implicit implementation must be public and match the name, parameters and return type.',
  code='interface IPrintable { void Print(); }')

q('Document كلاس، و IPrint و ISave واجهات. أي header يورث من Document ويعمل implement للاتنين؟',
  'Document is a class. IPrint and ISave are interfaces. Which header derives from Document and implements both interfaces?',
  ['class Report : Document : IPrint, ISave', 'class Report implements IPrint, ISave',
   'class Report : Document, IPrint, ISave', 'class Report : IPrint, ISave, Document'],
  ['class Report : Document : IPrint, ISave', 'class Report implements IPrint, ISave',
   'class Report : Document, IPrint, ISave', 'class Report : IPrint, ISave, Document'],
  2,
  'الكلاس الأساس بيتكتب الأول بعد النقطتين، وبعده الواجهات بفاصلة.',
  'The base class comes first after the colon, then the interfaces separated by commas.')

q('method المفروض تقبل أي كائن بيعمل implement لـ IPrintable وتنادي Print عليه. أي نوع باراميتر يوضّح العقد ده مباشرة؟',
  'A method should accept any object implementing IPrintable and call Print on it. Which parameter type exposes that contract directly?',
  ['IPrintable', 'string', 'Report', 'object'],
  ['IPrintable', 'string', 'Report', 'object'],
  0,
  'نوع الباراميتر يكون الواجهة نفسها، فأي كائن بيحقّقها يبقى مقبول.',
  'Type the parameter as the interface itself, so any implementing object is accepted.')

# ------------------------------------------------------- True / False 26-35
tf('الكلاس المشتق يقدر يضيف methods مش موجودة في الأساس.',
   'A derived class can add methods that its base class does not declare.',
   0,
   'الاشتقاق بيوسّع الكلاس، فالمشتق بيضيف أعضاء جديدة فوق اللي ورثها.',
   'A derived class extends the base, so it can add members of its own.')

tf('كلاس غير مرتبط يقدر يقرأ حقل protected من خلال أي مرجع public للكائن.',
   'An unrelated class can read a protected field through any public object reference.',
   1,
   'الـ protected متاح جوه الكلاس وفي المشتق منه بس، مش لأي كود برّه.',
   'protected is reachable inside the class and its subclasses only, not from unrelated code.')

tf('الكلاس sealed يصلح يكون أساس مباشر لكلاس تاني.',
   'A sealed class can serve as the direct base of another class.',
   1,
   'الـ sealed مقفول على الوراثة، فمينفعش يكون أساس.',
   'A sealed class cannot be inherited from, so it cannot serve as a base.')

tf('متغير من نوع كلاس أساس abstract يقدر يشير لكائن مشتق.',
   'A variable of an abstract base type can refer to a concrete derived object.',
   0,
   'ده بالظبط اللي بيخلّي الاستدعاء يتحدد بالكائن الفعلي وقت التشغيل.',
   'That is what lets a call resolve to the actual object at run time.')

tf('كلاس بيورث من كلاس تاني مينفعش يعمل implement لواجهة.',
   'A class that already derives from another class cannot implement an interface.',
   1,
   'يقدر: كلاس أساس واحد + أي عدد من الواجهات.',
   'It can: one base class plus any number of interfaces.')

tf('لو الكلاس معرّف بس constructor بياخد int، ده بيديه constructor بدون باراميتر تلقائي.',
   'Declaring only a constructor with a required int parameter also gives the class an automatic parameterless constructor.',
   1,
   'بمجرد ما تكتب constructor بإيدك، الافتراضي بيتشال، ولازم تكتبه لو محتاجه.',
   'As soon as you declare any constructor, the implicit parameterless one is gone.')

tf('الـ object initializer بيسند الخصائص قبل ما constructor الكائن يشتغل.',
   'An object initializer assigns properties before the instance constructor runs.',
   1,
   'الترتيب: constructor الأول، وبعده الـ object initializer بيسند الخصائص.',
   'The constructor runs first; the object initializer assigns afterwards.')

tf('الـ static constructor بيشتغل مرة مستقلة لكل كائن جديد.',
   'A static constructor runs separately for every new instance.',
   1,
   'بيشتغل مرة واحدة قبل أول استخدام للكلاس، مش لكل كائن.',
   'It runs once, before the type is first used, not per instance.')

tf('قسم واحد مرتبط بعدة موظفين مثال على multiplicity واحد لكثير.',
   'One department linked to several employees illustrates one-to-many multiplicity.',
   0,
   'قسم واحد ← موظفين كتير = واحد لكثير.',
   'One department to many employees is one-to-many.')

tf('في الـ aggregation، الجزء يقدر يوجد مستقل عن الكل.',
   'In aggregation, a part can exist independently of the whole.',
   0,
   'الـ aggregation تجميع ضعيف: الجزء بيعيش بعد ما الكل يروح.',
   'Aggregation is a weak whole-part link: the part outlives the whole.')


def main():
    src = open(CONTENT, encoding='utf-8').read()
    head = src[:src.find('{')]
    tail = src[src.rfind('}') + 1:]
    doc = json.loads(src[src.find('{'):src.rfind('}') + 1])
    sub = [s for s in doc['subjects'] if s['id'] == SUBJECT][0]

    bank2 = [f for f in sub['finals'] if f['id'] == 'final-02']
    if not bank2:
        sys.exit('final-02 not found')
    bank2[0]['scope'] = 'quiz'
    print('final-02 scope ->', bank2[0]['scope'])

    qs = []
    for i, item in enumerate(Q, 1):
        if len(item['car']) != len(item['cen']):
            sys.exit('q%d: choice count differs ar/en' % i)
        if not 0 <= item['correct'] < len(item['cen']):
            sys.exit('q%d: bad correctIndex' % i)
        qs.append({
            'id': 'q%d' % i,
            'key': '%s/%s/q%d' % (SUBJECT, BANK_ID, i),
            'mode': 'mcq',
            'type': 'mcq',
            'marks': item['marks'],
            'question': {'ar': item['ar'], 'en': item['en']},
            'image': None,
            'diagram': None,
            'choices': {'ar': item['car'], 'en': item['cen']},
            'correctIndex': item['correct'],
            'explanation': {'ar': item['ear'], 'en': item['een']},
        })
    total = sum(x['marks'] for x in qs)
    if total == int(total):
        total = int(total)
    bank3 = {
        'id': BANK_ID,
        'key': '%s/%s' % (SUBJECT, BANK_ID),
        'titleAr': 'OOP — بنك الأسئلة 3',
        'titleEn': 'OOP — Question Bank 3',
        'totalMarks': total,
        'questions': qs,
        'sourceLang': 'en',
        'scope': 'quiz',
    }
    sub['finals'] = [f for f in sub['finals'] if f['id'] != BANK_ID]
    idx = [i for i, f in enumerate(sub['finals']) if f['id'] == 'final-02'][0]
    sub['finals'].insert(idx + 1, bank3)
    print('added %s: %d questions, %s marks' % (BANK_ID, len(qs), total))
    print('order now:', [f['id'] for f in sub['finals']])

    out = head + json.dumps(doc, ensure_ascii=False, separators=(',', ':')) + tail
    open(CONTENT, 'w', encoding='utf-8').write(out)
    print('content.js written', len(out), 'bytes')


if __name__ == '__main__':
    main()
