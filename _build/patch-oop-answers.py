#!/usr/bin/env python3
"""Replace the cropped paper photos in the OOP papers with transcribed code
blocks and cleanly redrawn diagrams, and complete every written model answer.

Run before add-oop-papers.py. Idempotent: it sets the fields it owns.
"""
import json
import os

SITE = '/tmp/site'
SPEC = os.path.join(SITE, '_build/oop-papers.json')

CODE = {}

CODE[('oop-2026', '2')] = '''class Program
{
    static void Main(string[] args)
    {
        Console.WriteLine( vol(10));
        Console.WriteLine( vol(2.5f, 5));
        Console.WriteLine( vol( 5l, 4, 5));
        Console.ReadLine();
    }
    static int vol(int x)
    {
        return(x * x * x);
    }
    static float vol(float r,  int h)
    {
        return(3.14f * r * r * h);
    }
    static long vol(long l,  int b,  int h)
    {
        return(l * b * h);
    }
}'''

CODE[('oop-2026', '2.a')] = '''class maths
{
    public int fun(int i)
    {
        return(i > 0 ? i : i * -1);
    }
    public long fun(long l)
    {
        return(l > 0 ? l : l * -1);
    }
    public double fun( double dd)
    {
        return(dd > 0 ? dd : dd * -1);
    }
}
class Program
{
    static void Main(string[] args)
    {
        maths obj = new maths();
        int i = -25;
        int j ;
        long l = -100000 ;
        long m;
        double d = -12.34;
        double e;
        j = obj.fun(i);
        m = obj.fun(l);
        e = obj.fun(d);
        Console.WriteLine(j + " " + m + " " + e);
        Console.ReadLine();
    }
}'''

CODE[('oop-2026', '2.b')] = '''class maths
{
    public int fun(int k, int y, int n)
    {
        Console.WriteLine(k + " " + y + " " + n);
        return (x);
    }
    public int fun1(int t, float z)
    {
        Console.WriteLine(t + " " + z);
        return t;
    }
}
class Program
{
    static void Main(string[] args)
    {
        maths obj = new maths();
        int b = 90;
        int c = 100;
        int d ;
        float i;
        int i = obj.fun(b, c, 12);
        int j = (obj.fun1(12, 14.78f));
        Console.ReadLine();
    }
}'''

CODE[('oop-2026', '2.c')] = '''class sample
{
    public int i;
    void display()
    {
        Console.WriteLine(i);
    }
}
class sample1 : sample
{
    public int j;
    public void display()
    {
        Console.WriteLine(j);
    }
}
class Program
{
    static void Main(string[] args)
    {
        sample1 obj = new sample1();
        obj.i = 1;
        obj.j = 2;
        obj.display();
        Console.ReadLine();
    }
}'''

CODE[('oop-2026', '2.d')] = '''class sample
{
    protected int index;
    public sample()
    {
        index = 0;
    }
}
class sample1 : sample
{
    public void add()
    {
        index += 1;
    }
}
class Program
{
    static void Main(string[] args)
    {
        sample1 z = new sample1();
        z.add();
    }
}'''

CODE[('oop-2025', '1.c')] = '''public class Student {
private String name;
private String id;
private int credits;
public Student (String fullName, String studentID) {
name = fullName ;
id = studentID ;
credits = 0 ;
{
// Return the full name of this student .
.........
// Set a new name for this student .
.........
// Return the student ID of this student .
.........
// Add some credit points to the student's accumulated credits .
.........
// Check the number of credit points this student has accumulated .
// If it is less than 132, then print "Not yet grdauated", otherwise print "Graduated"
.........
// Print the student's name and ID number to the output terminal .
.........
}'''

CODE[('oop-2025', '2.b')] = '''class Employee {
private String name;
  private int id;
public Employee (String name, int id) {
name = name;
id = id; }
public void getName () { return name; }
public void getId () { return id; } }
class Manager implements Emp {
private String department;
public Manager (String name, int id, String department) {
this.name = name;
this.id = id;
this.department = department;}
public void getDeptment () { return department; } } }'''

CODE[('oop-2025', '2.e')] = '''public class Test
{
int x;
int y;
public Test (int x, int y)
{
x = x;
y = y; } }'''

FIGURES = {
    ('oop-2026', '3'): 'assets/papers/oop-2026-q3.svg',
    ('oop-2025', '2.c'): 'assets/papers/oop-2025-q2-c.svg',
}

ANS = {}

# إجابتين لسؤال واحد: مختصرة وموسّعة، كل واحدة بعنوانها.
SOLS = {}


def ans(paper, no, ar, en):
    ANS[(paper, no)] = (ar.strip('\n'), en.strip('\n'))


ans('oop-2026', '2.a', '''
الناتج سطر واحد: 25 100000 12.34

ليه: i قيمته -25 سالب، فدالة fun(int) بترجع i * -1 = 25. و l قيمته -100000 سالب، فدالة fun(long) بترجع l * -1 = 100000. و d قيمته -12.34 سالب، فدالة fun(double) بترجع d * -1 = 12.34. الكمبيوتر بيختار النسخة اللي نوع بارامترها مطابق لنوع المتغير اللي بنمرّره (int لـ int، long لـ long، double لـ double) من غير أي تحويل، فكل نداء بيروح للنسخة الصح. وبعدين Console.WriteLine بيكتب j ثم m ثم e بينهم مسافة، والنتيجة 25 ثم 100000 ثم 12.34.
''', '''
One line: 25 100000 12.34

Why: i is -25, so the int overload returns i * -1 = 25. l is -100000, so the long overload returns l * -1 = 100000. d is -12.34, so the double overload returns d * -1 = 12.34. The compiler picks the overload whose parameter type matches the argument exactly (int to int, long to long, double to double) with no conversion, so each call lands on the right version. Console.WriteLine then prints j, m and e separated by a space: 25, 100000 and 12.34.
''')

ans('oop-2026', '2.b', '''
الكود زي ما هو مطبوع مش هيترجم، وفيه خطأين:
1) الدالة fun بارامتراتها (k, y, n) لكن جواها return (x); و x مش معرّف في أي مكان في البرنامج.
2) المتغير i معرّف مرتين: float i; وبعديها int i = obj.fun(b, c, 12);

لو اتصلّحوا (return (k); وشيلنا التعريف التاني لـ i) الناتج سطرين:
90 100 12
12 14.78

fun(b, c, 12) بتطبع k + " " + y + " " + n يعني 90 100 12، وبترجع 90 اللي بيتخزن في i ومش بيتطبع. و fun1(12, 14.78f) بتطبع t + " " + z يعني 12 14.78، وبترجع 12 اللي بيتخزن في j ومش بيتطبع. مفيش أي طباعة لـ i أو j بعد كده، فالناتج هو السطرين دول بس.
''', '''
The listing as printed would not compile, for two reasons:
1) fun declares its parameters as (k, y, n) but its body returns (x), and x is not declared anywhere in the program.
2) i is declared twice: float i; and then int i = obj.fun(b, c, 12);

With those fixed (return (k); and one declaration of i) the output is two lines:
90 100 12
12 14.78

fun(b, c, 12) prints k + " " + y + " " + n, giving 90 100 12, and returns 90, which is stored in i and never printed. fun1(12, 14.78f) prints t + " " + z, giving 12 14.78, and returns 12, stored in j and never printed. Nothing prints i or j afterwards, so the two lines above are the whole output.
''')

ans('oop-2026', '2.c', '''
الناتج: 2

obj نوعه sample1، فـ obj.display() بتنادي النسخة اللي في sample1 اللي بتطبع j، و j = 2. النسخة اللي في sample بتطبع i بتتخبّى لأن sample1 عرّفت دالة بنفس الاسم، فمش هي اللي بتتنادى. و i = 1 متخزن في الكائن بس مفيش حاجة طبعتعه، فالسطر اللي بيظهر على الشاشة هو 2.
''', '''
Output: 2

obj is a sample1, so obj.display() runs the sample1 version, which prints j = 2. The sample version that prints i is hidden because sample1 declares a method with the same name, so it is never called. i = 1 is stored in the object but nothing prints it, so the only line on the screen is 2.
''')

ans('oop-2026', '2.d', '''
الكود مش بيطبع أي حاجة.

sample1 وارث من sample، فلما بنعمل new sample1() الـ constructor بتاع sample بيشتغل الأول ويحط index = 0. وبعدين z.add() بتزوّد index واحد فيبقى 1. لكن مفيش Console.WriteLine في البرنامج كله، فالبرنامج بيترجم ويشتغل ويخلص من غير أي ناتج على الشاشة، والقيمة 1 بتفضل جوه الكائن بس.
''', '''
Nothing is printed.

sample1 inherits from sample, so new sample1() runs the sample constructor first and sets index = 0. Then z.add() increases index by one, so it becomes 1. But there is no Console.WriteLine anywhere in the program, so it compiles, runs and ends without any output; the value 1 stays inside the object and is never shown.
''')

SOLS[('oop-2026', '3')] = [
    {
        'labelAr': 'إجابة مختصرة — المطلوب المباشر',
        'labelEn': 'Short answer — the direct requirement',
        'aAr': '''
شجرة الوراثة كما هي في الورقة، كل نوع وارث من النوع اللي فوقه.

```csharp
class Vehicle
{
}

class Bikes : Vehicle
{
}

class Scooter : Bikes
{
}

class Bicycle : Bikes
{
}

class Cars : Vehicle
{
}

class Car : Cars
{
}

class Van : Cars
{
}

class Buses : Vehicle
{
}

class Bus : Buses
{
}

class Trucks : Vehicle
{
}

class Truck : Trucks
{
}
```

الرسم بيوصّف علاقة وراثة بس: كل كلاس وارث بيكتب اسم اللي فوقه بعد النقطتين، فبياخد كل أعضائه ويزود عليها. مفيش خصائص ولا دوال في الرسم، فالكلاسات فاضية والوراثة نفسها هي المطلوبة. وللتأكد إن العلاقة شغالة: Scooter و Bus يقدروا يتحطوا في متغير من نوع Vehicle، و GetType().Name بيرجع اسم الكلاس الحقيقي فيطبع Scooter و Bus.
''',
        'aEn': '''
The inheritance tree exactly as the paper draws it, each type inheriting from the one above it.

```csharp
class Vehicle
{
}

class Bikes : Vehicle
{
}

class Scooter : Bikes
{
}

class Bicycle : Bikes
{
}

class Cars : Vehicle
{
}

class Car : Cars
{
}

class Van : Cars
{
}

class Buses : Vehicle
{
}

class Bus : Buses
{
}

class Trucks : Vehicle
{
}

class Truck : Trucks
{
}
```

The drawing describes one thing only, inheritance: each derived class names the class above it after the colon, so it gets all of that class's members and adds its own. There are no properties and no methods in the drawing, so the classes are empty and the inheritance itself is what the question asks for. To see the relationship work: a Scooter and a Bus can both be held in a Vehicle variable, and GetType().Name returns the real class, printing Scooter and Bus.
''',
    },
    {
        'labelAr': 'إجابة موسّعة — interface وخصائص تفرّق بين المركبات',
        'labelEn': 'Full answer — an interface and attributes that tell the vehicles apart',
        'aAr': '''
نفس الشجرة، بس مع interface وخصائص تفرّق بين المركبات فعلاً.

```csharp
interface IVehicle
{
    int Wheels { get; set; }
    double MaxSpeed { get; set; }
    string Describe();
}

abstract class Vehicle : IVehicle
{
    private int wheels;
    private double maxSpeed;

    public int Wheels
    {
        get { return wheels; }
        set { if (value > 0) { wheels = value; } }
    }

    public double MaxSpeed
    {
        get { return maxSpeed; }
        set { if (value > 0) { maxSpeed = value; } }
    }

    public abstract string Describe();
}

class Bikes : Vehicle
{
}

class Cars : Vehicle
{
}

class Buses : Vehicle
{
}

class Trucks : Vehicle
{
}

class Scooter : Bikes
{
    public Scooter() { Wheels = 2; MaxSpeed = 60; }

    public override string Describe()
    {
        return "Scooter: " + Wheels + " wheels, max " + MaxSpeed + " km/h";
    }
}

class Bicycle : Bikes
{
    public Bicycle() { Wheels = 2; MaxSpeed = 25; }

    public override string Describe()
    {
        return "Bicycle: " + Wheels + " wheels, max " + MaxSpeed + " km/h";
    }
}

class Car : Cars
{
    public Car() { Wheels = 4; MaxSpeed = 180; }

    public override string Describe()
    {
        return "Car: " + Wheels + " wheels, max " + MaxSpeed + " km/h";
    }
}

class Van : Cars
{
    public Van() { Wheels = 4; MaxSpeed = 140; }

    public override string Describe()
    {
        return "Van: " + Wheels + " wheels, max " + MaxSpeed + " km/h";
    }
}

class Bus : Buses
{
    public Bus() { Wheels = 6; MaxSpeed = 100; }

    public override string Describe()
    {
        return "Bus: " + Wheels + " wheels, max " + MaxSpeed + " km/h";
    }
}

class Truck : Trucks
{
    public Truck() { Wheels = 6; MaxSpeed = 90; }

    public override string Describe()
    {
        return "Truck: " + Wheels + " wheels, max " + MaxSpeed + " km/h";
    }
}

class Program
{
    static void Main(string[] args)
    {
        IVehicle[] all = { new Scooter(), new Bicycle(), new Car(), new Van(), new Bus(), new Truck() };
        for (int i = 0; i < all.Length; i++)
        {
            Console.WriteLine(all[i].Describe());
        }
        Console.ReadLine();
    }
}
```

الناتج:

```csharp
Scooter: 2 wheels, max 60 km/h
Bicycle: 2 wheels, max 25 km/h
Car: 4 wheels, max 180 km/h
Van: 4 wheels, max 140 km/h
Bus: 6 wheels, max 100 km/h
Truck: 6 wheels, max 90 km/h
```

ليه كده: الـ interface بيقول أي مركبة لازم تقدّم عدد العجلات والسرعة القصوى ووصف لنفسها، والكلاس المجرّد Vehicle بيحتفظ بالقيمتين وبيرفض أي قيمة صفر أو سالبة في الـ setter من غير ما يرمي استثناء، والشجرة زي ما هي: Bikes و Cars و Buses و Trucks تحت Vehicle وكل نوع حقيقي تحت مجموعته. والفرق بين المركبات بقى محسوس: سكوتر وبسكليتة ٢ عجلة بسرعات مختلفة، عربية وفان ٤ عجلات، أتوبيس وتريلا ٦ عجلات، وكل واحد بيحط قيمه في الـ constructor وبيرجع وصفه من Describe.

ولو المطلوب كان من غير interface: نفس الشجرة وتتحط الخصائص في Vehicle مباشرة، والفرق إن الـ interface بيفصل المطلوب من أي مركبة عن التنفيذ المشترك، فأي كلاس جديد لازم يطبّق نفس الأعضاء.
''',
        'aEn': '''
The same tree, with an interface and attributes that actually tell the vehicles apart.

```csharp
interface IVehicle
{
    int Wheels { get; set; }
    double MaxSpeed { get; set; }
    string Describe();
}

abstract class Vehicle : IVehicle
{
    private int wheels;
    private double maxSpeed;

    public int Wheels
    {
        get { return wheels; }
        set { if (value > 0) { wheels = value; } }
    }

    public double MaxSpeed
    {
        get { return maxSpeed; }
        set { if (value > 0) { maxSpeed = value; } }
    }

    public abstract string Describe();
}

class Bikes : Vehicle
{
}

class Cars : Vehicle
{
}

class Buses : Vehicle
{
}

class Trucks : Vehicle
{
}

class Scooter : Bikes
{
    public Scooter() { Wheels = 2; MaxSpeed = 60; }

    public override string Describe()
    {
        return "Scooter: " + Wheels + " wheels, max " + MaxSpeed + " km/h";
    }
}

class Bicycle : Bikes
{
    public Bicycle() { Wheels = 2; MaxSpeed = 25; }

    public override string Describe()
    {
        return "Bicycle: " + Wheels + " wheels, max " + MaxSpeed + " km/h";
    }
}

class Car : Cars
{
    public Car() { Wheels = 4; MaxSpeed = 180; }

    public override string Describe()
    {
        return "Car: " + Wheels + " wheels, max " + MaxSpeed + " km/h";
    }
}

class Van : Cars
{
    public Van() { Wheels = 4; MaxSpeed = 140; }

    public override string Describe()
    {
        return "Van: " + Wheels + " wheels, max " + MaxSpeed + " km/h";
    }
}

class Bus : Buses
{
    public Bus() { Wheels = 6; MaxSpeed = 100; }

    public override string Describe()
    {
        return "Bus: " + Wheels + " wheels, max " + MaxSpeed + " km/h";
    }
}

class Truck : Trucks
{
    public Truck() { Wheels = 6; MaxSpeed = 90; }

    public override string Describe()
    {
        return "Truck: " + Wheels + " wheels, max " + MaxSpeed + " km/h";
    }
}

class Program
{
    static void Main(string[] args)
    {
        IVehicle[] all = { new Scooter(), new Bicycle(), new Car(), new Van(), new Bus(), new Truck() };
        for (int i = 0; i < all.Length; i++)
        {
            Console.WriteLine(all[i].Describe());
        }
        Console.ReadLine();
    }
}
```

Output:

```csharp
Scooter: 2 wheels, max 60 km/h
Bicycle: 2 wheels, max 25 km/h
Car: 4 wheels, max 180 km/h
Van: 4 wheels, max 140 km/h
Bus: 6 wheels, max 100 km/h
Truck: 6 wheels, max 90 km/h
```

Why it is written that way: the interface states what every vehicle must offer, its number of wheels, its top speed and a description of itself; the abstract Vehicle holds the two values and rejects zero or negative input in the setters without throwing; and the tree stays as printed, Bikes, Cars, Buses and Trucks under Vehicle, with each concrete type under its group. The kinds now differ in something you can read: a scooter and a bicycle are 2 wheels at different speeds, a car and a van are 4, a bus and a truck are 6, and each one sets its own values in its constructor and returns its own description from Describe.

If the interface is not wanted: the same tree with the properties placed directly in Vehicle, and the difference is that the interface separates what any vehicle must offer from the shared implementation, so every new class has to supply the same members.
''',
    },
]

ans('oop-2025', '1.b.1', '''
الـ constructors أربع أنواع:

1) الـ Default constructor: من غير بارامترات، ولو مكتبتش أي constructor في الكلاس C# بتعمل واحد فاضي زيه.
public Student() { name = ""; credits = 0; }

2) الـ Parameterized constructor: بياخد بارامترات وبيستخدم عشان نعمل الكائن بقيم من الأول.
public Student(string n, int c) { name = n; credits = c; }

3) الـ Copy constructor: بياخد كائن من نفس الكلاس وينسخ بياناته في الكائن الجديد.
public Student(Student s) { name = s.name; credits = s.credits; }

4) الـ Static constructor: بيشتغل مرة واحدة بس قبل أول استخدام للكلاس، ومن غير access modifier ومن غير بارامترات.
static Student() { count = 0; }
''', '''
There are four kinds of constructors:

1) Default constructor: no parameters; if a class declares no constructor at all, C# supplies an empty one like this.
public Student() { name = ""; credits = 0; }

2) Parameterized constructor: takes parameters so the object is created with its values already set.
public Student(string n, int c) { name = n; credits = c; }

3) Copy constructor: takes an object of the same class and copies its data into the new object.
public Student(Student s) { name = s.name; credits = s.credits; }

4) Static constructor: runs once, before the class is used the first time, with no access modifier and no parameters.
static Student() { count = 0; }
''')

ans('oop-2025', '1.b.2', '''
abstract class: كلاس عادي فيه تنفيذ جاهز ودوال abstract من غير تنفيذ، وفيه حقول و constructors، والكلاس الوارث بيورث منه كلاس واحد بس (وراثة واحدة).
abstract class Shape
{
    protected int x;
    public abstract double Area();
    public void Move() { x = x + 1; }
}
class Circle : Shape
{
    public double R;
    public override double Area() { return 3.14 * R * R; }
}

interface: عقد فيه توقيعات الدوال بس من غير أي تنفيذ، والكلاس بياخده بنفس نقطتين الوراثة في C#، وممكن الكلاس الواحد ياخد أكتر من interface، ومفيهوش حقول.
interface IDrawable
{
    void Draw();
}
class Square : IDrawable
{
    public void Draw() { Console.WriteLine("square"); }
}

الفرق في سطر: الـ abstract class بيقول «ده الأساس وشوية كود جاهز وريثه لازم يكمّل»، والـ interface بيقول «أي كلاس ياخدني لازم يعمل الدوال دي»، والاتنين مش بيتعمل منهم كائن.
''', '''
abstract class: a normal class with ready-made code plus abstract members with no body, fields and constructors; a class inherits from one abstract class only.
abstract class Shape
{
    protected int x;
    public abstract double Area();
    public void Move() { x = x + 1; }
}
class Circle : Shape
{
    public double R;
    public override double Area() { return 3.14 * R * R; }
}

interface: a contract of method signatures only, with no implementation; a class takes it with the same colon as inheritance, a class can take several interfaces, and it holds no fields.
interface IDrawable
{
    void Draw();
}
class Square : IDrawable
{
    public void Draw() { Console.WriteLine("square"); }
}

In one line: an abstract class says "this is the base, here is shared code, finish the rest", an interface says "any class that takes me must implement these methods", and neither can be instantiated.
''')

ans('oop-2025', '1.b.3', '''
معالجة الاستثناءات مهمة لأنها:
1) بتمنع البرنامج إنه يقف فجأة لما يحصل خطأ وقت التشغيل.
2) بتفصل كود معالجة الخطأ عن الكود الأساسي، فالقراءة تبقى أسهل.
3) بتطلع رسالة مفهومة للمستخدم بدل ما البرنامج يقع.
4) الـ finally بتنضّف الموارد (ملفات واتصالات) سواء حصل خطأ أو لأ.

try
{
    int x = int.Parse(Console.ReadLine());
    Console.WriteLine(10 / x);
}
catch (DivideByZeroException)
{
    Console.WriteLine("Cannot divide by zero");
}
catch (FormatException)
{
    Console.WriteLine("Input is not a number");
}
finally
{
    Console.WriteLine("Done");
}
''', '''
Exception handling matters because it:
1) stops the program from crashing on a run-time error;
2) keeps the error-handling code apart from the main logic, which keeps it readable;
3) shows the user a clear message instead of a crash;
4) releases resources in finally whether an error happened or not.

try
{
    int x = int.Parse(Console.ReadLine());
    Console.WriteLine(10 / x);
}
catch (DivideByZeroException)
{
    Console.WriteLine("Cannot divide by zero");
}
catch (FormatException)
{
    Console.WriteLine("Input is not a number");
}
finally
{
    Console.WriteLine("Done");
}
''')

ans('oop-2025', '1.b.4', '''
public: متاح من أي مكان.
public int Id;

private: جوه الكلاس بس، وهو الافتراضي لأعضاء الكلاس.
private int credits;

protected: جوه الكلاس والكلاسات الوارثة.
protected string name;

internal: جوه نفس الـ assembly بس.
internal int count;

protected internal: من نفس الـ assembly أو من كلاس وارث.
private protected: من كلاس وارث في نفس الـ assembly بس.

مثال بيوضح الفرق:
class Employee
{
    public int Id;
    protected string name;
    private int salary;
}
class Manager : Employee
{
    public void Show()
    {
        Console.WriteLine(Id);
        Console.WriteLine(name);
        Console.WriteLine(salary);
    }
}
السطر الأخير مش هيترجم لأن salary private، وده اللي بيخلي private يمنع الوصول من الكلاس الوارث.
''', '''
public: reachable from anywhere.
public int Id;

private: inside the class only, and the default for class members.
private int credits;

protected: inside the class and its derived classes.
protected string name;

internal: inside the same assembly only.
internal int count;

protected internal: same assembly or a derived class.
private protected: a derived class inside the same assembly only.

An example that shows the difference:
class Employee
{
    public int Id;
    protected string name;
    private int salary;
}
class Manager : Employee
{
    public void Show()
    {
        Console.WriteLine(Id);
        Console.WriteLine(name);
        Console.WriteLine(salary);
    }
}
The last line does not compile because salary is private, which is exactly what private blocks.
''')

ans('oop-2025', '1.c', '''
public class Student {
private String name;
private String id;
private int credits;
public Student (String fullName, String studentID) {
name = fullName ;
id = studentID ;
credits = 0 ;
}
public String getFullName () { return name; }
public void setName (String newName) { name = newName; }
public String getID () { return id; }
public void addCredits (int points) { credits = credits + points; }
public void checkGraduated () {
if (credits < 132) { Console.WriteLine("Not yet grdauated"); }
else { Console.WriteLine("Graduated"); }
}
public void print () {
Console.WriteLine(name + " " + id);
}
}

ترتيب الفراغات زي التعليقات اللي قبلها: الأول getFullName (بترجع name)، والتاني setName (بتغيّر name)، والتالت getID (بترجع id)، والرابع addCredits (بتزوّد credits)، والخامس checkGraduated (بتقارن credits بـ 132)، والسادس print (بتطبع name و id).

ملاحظة على الورقة: بعد credits = 0 ; فيه قوس مفتوح { في مكان قوس قفل الـ constructor، والكود فوق بيقفل الـ constructor هناك. والباقي منقول زي ما هو مطبوع، بما فيه كلمة "Not yet grdauated" المطبوعة غلط في الورقة.
''', '''
public class Student {
private String name;
private String id;
private int credits;
public Student (String fullName, String studentID) {
name = fullName ;
id = studentID ;
credits = 0 ;
}
public String getFullName () { return name; }
public void setName (String newName) { name = newName; }
public String getID () { return id; }
public void addCredits (int points) { credits = credits + points; }
public void checkGraduated () {
if (credits < 132) { Console.WriteLine("Not yet grdauated"); }
else { Console.WriteLine("Graduated"); }
}
public void print () {
Console.WriteLine(name + " " + id);
}
}

The blanks in the order of the comments: getFullName (returns name), setName (changes name), getID (returns id), addCredits (adds to credits), checkGraduated (compares credits with 132) and print (prints name and id).

Note on the paper: after credits = 0 ; there is an opening brace where the constructor's closing brace belongs, and the code above closes the constructor there. Everything else is transcribed as printed, including the misspelled "Not yet grdauated".
''')

ans('oop-2025', '1.d', '''
using System;
using System.Collections.Generic;

abstract class Account
{
    public int AccountNumber { get; set; }
    public string AccountHolder { get; set; }
    public decimal Balance { get; protected set; }
    public abstract void Deposit(decimal amount);
    public abstract void Withdraw(decimal amount);
}

class SavingsAccount : Account
{
    public decimal Rate { get; set; }
    public SavingsAccount() { Rate = 0.1m; }
    public override void Deposit(decimal amount)
    {
        if (amount <= 0) { Console.WriteLine("Amount must be positive"); return; }
        Balance = Balance + amount;
    }
    public override void Withdraw(decimal amount)
    {
        if (amount <= 0) { Console.WriteLine("Amount must be positive"); return; }
        if (amount > Balance) { throw new InvalidOperationException("Amount exceeds the balance"); }
        Balance = Balance - amount;
    }
    public decimal Interest() { return Balance * Rate; }
}

class CheckingAccount : Account
{
    public decimal Limit { get; set; }
    public CheckingAccount() { Limit = 1000m; }
    public override void Deposit(decimal amount)
    {
        if (amount <= 0) { Console.WriteLine("Amount must be positive"); return; }
        Balance = Balance + amount;
    }
    public override void Withdraw(decimal amount)
    {
        if (amount <= 0) { Console.WriteLine("Amount must be positive"); return; }
        if (Balance - amount < -Limit) { Console.WriteLine("Overdraft limit exceeded"); return; }
        Balance = Balance - amount;
    }
}

interface IDrawable
{
    void Draw();
}

class AccountStatement : IDrawable
{
    private Account account;
    public AccountStatement(Account a) { account = a; }
    public void Draw()
    {
        Console.WriteLine(account.AccountNumber + " | " + account.AccountHolder + " | " + account.Balance);
    }
}

class Bank
{
    private List<Account> accounts = new List<Account>();
    public void Add(Account a) { accounts.Add(a); }
    public void Remove(Account a) { accounts.Remove(a); }
    public void Display()
    {
        foreach (Account a in accounts) { new AccountStatement(a).Draw(); }
    }
}

class Program
{
    static void Main()
    {
        SavingsAccount s = new SavingsAccount();
        s.AccountNumber = 1;
        s.AccountHolder = "Ali";
        CheckingAccount c = new CheckingAccount();
        c.AccountNumber = 2;
        c.AccountHolder = "Mona";
        Bank bank = new Bank();
        bank.Add(s);
        bank.Add(c);
        s.Deposit(500);
        s.Withdraw(200);
        c.Deposit(100);
        c.Withdraw(900);
        bank.Display();
        Console.WriteLine(s.Interest());
        try
        {
            s.Withdraw(1000);
        }
        catch (InvalidOperationException ex)
        {
            Console.WriteLine(ex.Message);
        }
    }
}

الناتج:
1 | Ali | 300
2 | Mona | -800
30.0
Amount exceeds the balance

الشرح: Account كلاس abstract فيه البيانات ودالتين abstract، فمينفعش نعمل منه كائن مباشرة. SavingsAccount بيحسب الفايدة وبيسمح بالسحب في حدود الرصيد، ولو المبلغ أكبر بيرمي استثناء زي ما السؤال طالب. CheckingAccount بيسمح بالسحب على المكشوف لحد Limit. الـ IDrawable بيتنفذ في AccountStatement اللي بيطبع بيان الحساب، والـ Bank بيحفظ الحسابات في List ويضيف ويشيل ويعرض. الـ Main بيعمل حسابين ويجرب كل حاجة: الأول بيخلص على 300 والتاني على -800، والفايدة 300 × 0.1 = 30، والمحاولة الأخيرة بترمي الاستثناء فالـ catch بيطبع رسالته.
''', '''
using System;
using System.Collections.Generic;

abstract class Account
{
    public int AccountNumber { get; set; }
    public string AccountHolder { get; set; }
    public decimal Balance { get; protected set; }
    public abstract void Deposit(decimal amount);
    public abstract void Withdraw(decimal amount);
}

class SavingsAccount : Account
{
    public decimal Rate { get; set; }
    public SavingsAccount() { Rate = 0.1m; }
    public override void Deposit(decimal amount)
    {
        if (amount <= 0) { Console.WriteLine("Amount must be positive"); return; }
        Balance = Balance + amount;
    }
    public override void Withdraw(decimal amount)
    {
        if (amount <= 0) { Console.WriteLine("Amount must be positive"); return; }
        if (amount > Balance) { throw new InvalidOperationException("Amount exceeds the balance"); }
        Balance = Balance - amount;
    }
    public decimal Interest() { return Balance * Rate; }
}

class CheckingAccount : Account
{
    public decimal Limit { get; set; }
    public CheckingAccount() { Limit = 1000m; }
    public override void Deposit(decimal amount)
    {
        if (amount <= 0) { Console.WriteLine("Amount must be positive"); return; }
        Balance = Balance + amount;
    }
    public override void Withdraw(decimal amount)
    {
        if (amount <= 0) { Console.WriteLine("Amount must be positive"); return; }
        if (Balance - amount < -Limit) { Console.WriteLine("Overdraft limit exceeded"); return; }
        Balance = Balance - amount;
    }
}

interface IDrawable
{
    void Draw();
}

class AccountStatement : IDrawable
{
    private Account account;
    public AccountStatement(Account a) { account = a; }
    public void Draw()
    {
        Console.WriteLine(account.AccountNumber + " | " + account.AccountHolder + " | " + account.Balance);
    }
}

class Bank
{
    private List<Account> accounts = new List<Account>();
    public void Add(Account a) { accounts.Add(a); }
    public void Remove(Account a) { accounts.Remove(a); }
    public void Display()
    {
        foreach (Account a in accounts) { new AccountStatement(a).Draw(); }
    }
}

class Program
{
    static void Main()
    {
        SavingsAccount s = new SavingsAccount();
        s.AccountNumber = 1;
        s.AccountHolder = "Ali";
        CheckingAccount c = new CheckingAccount();
        c.AccountNumber = 2;
        c.AccountHolder = "Mona";
        Bank bank = new Bank();
        bank.Add(s);
        bank.Add(c);
        s.Deposit(500);
        s.Withdraw(200);
        c.Deposit(100);
        c.Withdraw(900);
        bank.Display();
        Console.WriteLine(s.Interest());
        try
        {
            s.Withdraw(1000);
        }
        catch (InvalidOperationException ex)
        {
            Console.WriteLine(ex.Message);
        }
    }
}

Output:
1 | Ali | 300
2 | Mona | -800
30.0
Amount exceeds the balance

How it works: Account is abstract and holds the data plus two abstract methods, so no object is created from it directly. SavingsAccount computes interest and only withdraws within the balance, throwing when the amount is larger, as the question asks. CheckingAccount allows an overdraft up to Limit. IDrawable is implemented by AccountStatement, which prints one account line, and Bank keeps a List of accounts with add, remove and display. Main creates two accounts and exercises everything: the first ends at 300 and the second at -800, interest is 300 times 0.1 = 30, and the last withdrawal throws so the catch prints its message.
''')

ans('oop-2025', '2.b', '''
الأخطاء اللي في الكود:
1) كلاس Employee مش معرّف public، فمش بيتشاف من بره.
2) الـ constructor مكتوب فيه name = name; و id = id; من غير this.، فالبارامتر بيتسند لنفسه والحقول بتفضل فاضية وصفر.
3) getName و getId و getDeptment معرّفين void مع إنهم بيرجعوا قيم، وده خطأ ترجمة.
4) name و id معرّفين private في Employee، فكلاس Manager مش شايفهم؛ لازم protected أو نستخدم خصائص.
5) كلاس Manager مكتوب implements Emp وده مش C#، والصح : والمفروض يورث من Employee مش من كلاس اسمه Emp.
6) اسم الدالة getDeptment غلط إملائي، والصح getDepartment.
7) آخر سطر في Manager فيه أقواس زيادة: return department; } } }.

بعد الإصلاح:
public class Employee
{
    protected string name;
    protected int id;
    public Employee(string name, int id)
    {
        this.name = name;
        this.id = id;
    }
    public string getName() { return name; }
    public int getId() { return id; }
}

public class Manager : Employee
{
    private string department;
    public Manager(string name, int id, string department) : base(name, id)
    {
        this.department = department;
    }
    public string getDepartment() { return department; }
}

بكده الكود بيترجم: Manager بيورث من Employee ويستخدم base عشان يمرّر name و id للـ constructor بتاع الأب، والحقول protected فالكلاس الوارث شايفها.
''', '''
The problems in the code:
1) class Employee is not public, so it cannot be reached from outside.
2) The constructor writes name = name; and id = id; without this., so the parameter is assigned to itself and the fields stay empty and zero.
3) getName, getId and getDeptment are declared void although they return values, which is a compile error.
4) name and id are private in Employee, so Manager cannot see them; they need to be protected (or exposed as properties).
5) Manager is written as implements Emp, which is not C#, and it should inherit from Employee, not from a class named Emp.
6) getDeptment is misspelled; it should be getDepartment.
7) The last line of Manager has extra braces: return department; } } }.

After fixing:
public class Employee
{
    protected string name;
    protected int id;
    public Employee(string name, int id)
    {
        this.name = name;
        this.id = id;
    }
    public string getName() { return name; }
    public int getId() { return id; }
}

public class Manager : Employee
{
    private string department;
    public Manager(string name, int id, string department) : base(name, id)
    {
        this.department = department;
    }
    public string getDepartment() { return department; }
}

Now it compiles: Manager inherits from Employee, uses base to pass name and id to the parent constructor, and the protected fields are visible to the derived class.
''')

ans('oop-2025', '2.c', '''
using System.Collections.Generic;

class Member
{
    public string name;
    public string address;
    public string getName() { return name; }
    public string getAddress() { return address; }
    public virtual int getFee() { return 0; }
}

class StandardMember : Member
{
    public override int getFee() { return 0; }
}

class SeniorMember : Member
{
    public int fee;
    public override int getFee() { return fee; }
}

class Society
{
    public string name;
    private List<Member> members = new List<Member>();
    public void addMember(string name, string address)
    {
        StandardMember m = new StandardMember();
        m.name = name;
        m.address = address;
        members.Add(m);
    }
    public void addSeniorMember(string name, string address, int fee)
    {
        SeniorMember m = new SeniorMember();
        m.name = name;
        m.address = address;
        m.fee = fee;
        members.Add(m);
    }
    public int getFeeTotal()
    {
        int total = 0;
        foreach (Member m in members) { total = total + m.getFee(); }
        return total;
    }
}

الشرح: كل مستطيل في الرسم بقى كلاس. Member فيه name و address والدوال التلاتة، و getFee متعرّفة virtual عشان الكلاسات الوارثة تعيد تعريفها. السهم من Society لـ Member معناه association، يعني Society عندها مجموعة من الأعضاء، عشان كده حطينا List<Member> جواها وهي اللي بتعمل الأعضاء في addMember و addSeniorMember. المثلث المفتوح معناه وراثة، فـ StandardMember و SeniorMember وارثين من Member وبيعيدوا تعريف getFee. SeniorMember عنده حقل fee بيرجعه، و StandardMember مفيهوش حقل fee في الرسم فبيرجع 0. getFeeTotal بتجمع الفلوس بس لما بتنادي getFee على نوع Member، فكل عضو بيرجع قيمته هو.
''', '''
using System.Collections.Generic;

class Member
{
    public string name;
    public string address;
    public string getName() { return name; }
    public string getAddress() { return address; }
    public virtual int getFee() { return 0; }
}

class StandardMember : Member
{
    public override int getFee() { return 0; }
}

class SeniorMember : Member
{
    public int fee;
    public override int getFee() { return fee; }
}

class Society
{
    public string name;
    private List<Member> members = new List<Member>();
    public void addMember(string name, string address)
    {
        StandardMember m = new StandardMember();
        m.name = name;
        m.address = address;
        members.Add(m);
    }
    public void addSeniorMember(string name, string address, int fee)
    {
        SeniorMember m = new SeniorMember();
        m.name = name;
        m.address = address;
        m.fee = fee;
        members.Add(m);
    }
    public int getFeeTotal()
    {
        int total = 0;
        foreach (Member m in members) { total = total + m.getFee(); }
        return total;
    }
}

How it maps: every box in the drawing becomes a class. Member holds name, address and the three methods, and getFee is virtual so the derived classes can override it. The arrow from Society to Member is an association, meaning Society holds a set of members, which is why it carries a List<Member> and creates the members inside addMember and addSeniorMember. The open triangle is inheritance, so StandardMember and SeniorMember derive from Member and override getFee. SeniorMember has a fee field and returns it; StandardMember has no fee field in the drawing, so it returns 0. getFeeTotal sums the fees by calling getFee on a Member reference, so each member returns its own value.
''')

ans('oop-2025', '2.d', '''
class Time
{
    private int hours;
    private int minutes;
    private int seconds;

    public Time(int h, int m, int s)
    {
        hours = h;
        minutes = m;
        seconds = s;
        Normalize();
    }

    private void Normalize()
    {
        minutes = minutes + seconds / 60;
        seconds = seconds % 60;
        hours = hours + minutes / 60;
        minutes = minutes % 60;
        hours = hours % 24;
    }

    public void Add(Time t)
    {
        hours = hours + t.hours;
        minutes = minutes + t.minutes;
        seconds = seconds + t.seconds;
        Normalize();
    }

    public string ToReadable()
    {
        return hours.ToString("00") + ":" + minutes.ToString("00") + ":" + seconds.ToString("00");
    }
}

class Program
{
    static void Main(string[] args)
    {
        Time a = new Time(1, 50, 40);
        a.Add(new Time(0, 20, 30));
        Console.WriteLine(a.ToReadable());
    }
}

الناتج:
02:11:10

الشرح: الحقول private فالوقت متحمي من التعديل المباشر، والـ constructor بياخد الساعات والدقايق والثواني وبينادي Normalize عشان يظبط القيم لو دخلت أكبر من حدودها. Add بتجمع الوقت التاني على الحالي وبعدين تنادي Normalize تاني. Normalize بتحوّل الثواني الزيادة لدقايق والدقايق الزيادة لساعات وبترجع الساعات لجوه الـ 24. ToReadable بتطبع كل جزء برقمين، و 1:50:40 + 0:20:30 = 2:11:10.
''', '''
class Time
{
    private int hours;
    private int minutes;
    private int seconds;

    public Time(int h, int m, int s)
    {
        hours = h;
        minutes = m;
        seconds = s;
        Normalize();
    }

    private void Normalize()
    {
        minutes = minutes + seconds / 60;
        seconds = seconds % 60;
        hours = hours + minutes / 60;
        minutes = minutes % 60;
        hours = hours % 24;
    }

    public void Add(Time t)
    {
        hours = hours + t.hours;
        minutes = minutes + t.minutes;
        seconds = seconds + t.seconds;
        Normalize();
    }

    public string ToReadable()
    {
        return hours.ToString("00") + ":" + minutes.ToString("00") + ":" + seconds.ToString("00");
    }
}

class Program
{
    static void Main(string[] args)
    {
        Time a = new Time(1, 50, 40);
        a.Add(new Time(0, 20, 30));
        Console.WriteLine(a.ToReadable());
    }
}

Output:
02:11:10

How it works: the fields are private so the time cannot be changed from outside; the constructor takes hours, minutes and seconds and calls Normalize so out-of-range values are pulled back into shape. Add sums the other time into the current one and normalizes again. Normalize carries extra seconds into minutes, extra minutes into hours and wraps hours inside 24. ToReadable prints each part with two digits, and 1:50:40 + 0:20:30 = 2:11:10.
''')

ans('oop-2025', '2.e', '''
المشكلة: البارامترات ليها نفس أسماء الحقول، فـ x = x; بتسند البارامتر لنفسه والحقول مش بتتغيّر، فالكائن بيفضل بقيم صفر. الحل: نستخدم this. عشان نحدد إن اللي على الشمال هو الحقل.

public class Test
{
    private int x;
    private int y;
    public Test(int x, int y)
    {
        this.x = x;
        this.y = y;
    }
}

بعد الإصلاح new Test(5, 7) بيخلي x = 5 و y = 7، وقبل الإصلاح كانوا هيفضلوا 0 و 0.
''', '''
The problem: the parameters have the same names as the fields, so x = x; assigns the parameter to itself and the fields never change, leaving the object at zero. The fix is to use this. so the left-hand side is the field.

public class Test
{
    private int x;
    private int y;
    public Test(int x, int y)
    {
        this.x = x;
        this.y = y;
    }
}

After the fix new Test(5, 7) leaves x = 5 and y = 7; before it, both stayed 0.
''')

ans('oop-2025', '2.f', '''
class Program
{
    static void Main()
    {
        while (true)
        {
            try
            {
                Console.Write("Enter first number: ");
                int a = int.Parse(Console.ReadLine());
                Console.Write("Enter second number: ");
                int b = int.Parse(Console.ReadLine());
                Console.WriteLine("Result = " + (a / b));
                break;
            }
            catch (DivideByZeroException)
            {
                Console.WriteLine("Cannot divide by zero, try again.");
            }
            catch (FormatException)
            {
                Console.WriteLine("Please enter valid numbers.");
            }
        }
    }
}

الشرح: الـ while (true) بتخلي البرنامج يفضل يسأل لحد ما القسمة تنجح، والـ break بعد الطباعة هي اللي بتخرج من اللفة. لو b = 0 القسمة على صفر في int بترمي DivideByZeroException فالـ catch بيطبع الرسالة ويرجع يسأل تاني. ولو المستخدم كتب حاجة مش رقم، int.Parse بترمي FormatException فالـ catch التاني بيطبع رسالته. يعني الرسالة بتظهر والمستخدم بيدخل الأرقام تاني زي ما السؤال طالب.
''', '''
class Program
{
    static void Main()
    {
        while (true)
        {
            try
            {
                Console.Write("Enter first number: ");
                int a = int.Parse(Console.ReadLine());
                Console.Write("Enter second number: ");
                int b = int.Parse(Console.ReadLine());
                Console.WriteLine("Result = " + (a / b));
                break;
            }
            catch (DivideByZeroException)
            {
                Console.WriteLine("Cannot divide by zero, try again.");
            }
            catch (FormatException)
            {
                Console.WriteLine("Please enter valid numbers.");
            }
        }
    }
}

How it works: while (true) keeps asking until the division succeeds, and the break after printing is what leaves the loop. If b is 0, integer division throws DivideByZeroException, the catch prints the message and the loop asks again. If the user types something that is not a number, int.Parse throws FormatException and the second catch prints its message. So the error shows and the user re-enters the numbers, as the question asks.
''')

NOTES = {
    'oop-2026': (
        'الورقة 4 صفحات: سؤال 1 اختيار من متعدد (20 درجة)، سؤال 2 أربع أكواد تطلع ناتجها (20 درجة)، سؤال 3 رسم علاقة تكتبها بكود C# (20 درجة). '
        'أكواد الورقة منقولة نصًا ومكتوبة بصندوق كود زي ما هي مطبوعة، والرسم (شجرة Vehicle) مرسوم من جديد بنفس محتواه. '
        'الإجابات من قواعد C# نفسها مش من العلامات المكتوبة بالقلم على الورقة.',
        'The paper is 4 pages: Q1 multiple choice (20 marks), Q2 four code snippets to trace (20 marks), Q3 a class relationship to write in C# (20 marks). '
        'The paper\'s code is transcribed word for word and shown in a code block, and the Vehicle tree is redrawn with the same content. '
        'The answers come from C# itself, not from the handwritten marks on the scan.',
    ),
    'oop-2025': (
        'الورقة 3 صفحات: سؤال 1 (30 درجة) فيه فراغات وأسئلة مقالية وكود ناقص وتصميم نظام بنكي، وسؤال 2 (30 درجة) فيه اختيار من متعدد وتصحيح كود وتحويل UML لكود وتصميم كلاس. '
        'الورقة مش بتطبع درجة لكل سؤال، فحطينا درجتين لكل سؤال اختيار من متعدد والباقي بدون درجات. '
        'الأكواد منقولة نصًا ومكتوبة بصندوق كود، ورسم الـ UML (Society و Member) مرسوم من جديد بنفس محتواه. '
        'الإجابات من المادة نفسها مش من العلامات المكتوبة بالقلم.',
        'The paper is 3 pages: Q1 (30 marks) has fill-in-the-blanks, essay questions, a code completion and a banking system design; Q2 (30 marks) has multiple choice, code fixing, a UML-to-code question and a class design. '
        'The paper prints no per-question marks, so the multiple-choice items carry two marks each and the rest carry none. '
        'The code is transcribed word for word into code blocks, and the Society/Member UML is redrawn with the same content. '
        'The answers come from the subject material, not from the handwritten marks.',
    ),
}

# A paper can use the same number twice: OOP 2026 has multiple-choice item 2 and
# 3 and also written questions 2.a-2.d and 3. A key only applies to this type.
TYPE_OF = {
    ('oop-2026', '2'): 'mcq',
    ('oop-2026', '3'): 'essay',
}

FIX_MCQ_EXP = {
    ('oop-2026', '2'): (
        'vol(10) بتنادي نسخة int وبترجع 1000. vol(2.5f, 5) بتنادي نسخة float وبترجع 3.14 × 2.5 × 2.5 × 5 = 98.125. vol(5l, 4, 5) بتنادي نسخة long وبترجع 5 × 4 × 5 = 100. فالناتج 1000 / 98.125 / 100، وده الخيار d.',
        'vol(10) picks the int overload and returns 1000. vol(2.5f, 5) picks the float overload and returns 3.14 × 2.5 × 2.5 × 5 = 98.125. vol(5l, 4, 5) picks the long overload and returns 5 × 4 × 5 = 100. So the output is 1000 / 98.125 / 100, which is option d.',
    ),
}


def main():
    spec = json.load(open(SPEC, encoding='utf-8'))
    seen = set()
    for p in spec['papers']:
        pid = p['id']
        if pid in NOTES:
            p['noteAr'], p['noteEn'] = NOTES[pid]
        for q in p['questions']:
            # this script owns the figure fields: start from none so a figure that
            # moved to another question does not linger on the old one.
            q.pop('image', None)
            q.pop('code', None)
            if q['type'] == 'mcq':
                q.pop('aAr', None)
                q.pop('aEn', None)
            k = (pid, q['no'])
            if k in TYPE_OF and q['type'] != TYPE_OF[k]:
                continue
            if k in CODE:
                q['code'] = CODE[k]
                q.pop('image', None)
                seen.add(('code',) + k)
            if k in FIGURES:
                q['image'] = FIGURES[k]
                seen.add(('fig',) + k)
            if k in SOLS:
                q['sols'] = SOLS[k]
                q.pop('aAr', None)
                q.pop('aEn', None)
                seen.add(('sol',) + k)
            if k in ANS:
                q['aAr'], q['aEn'] = ANS[k]
                seen.add(('ans',) + k)
            if k in FIX_MCQ_EXP:
                q['expAr'], q['expEn'] = FIX_MCQ_EXP[k]
                seen.add(('exp',) + k)

    want = (set(('code',) + k for k in CODE) | set(('fig',) + k for k in FIGURES)
            | set(('ans',) + k for k in ANS) | set(('exp',) + k for k in FIX_MCQ_EXP)
            | set(('sol',) + k for k in SOLS))
    missing = want - seen
    if missing:
        raise SystemExit('not applied: %s' % sorted(missing))

    for p in spec['papers']:
        for q in p['questions']:
            img = q.get('image')
            if img and not img.endswith('.svg'):
                raise SystemExit('%s %s still points at a photo: %s' % (p['id'], q['no'], img))
            if img and not os.path.exists(os.path.join(SITE, img)):
                raise SystemExit('%s %s: missing %s' % (p['id'], q['no'], img))

    open(SPEC, 'w', encoding='utf-8').write(
        json.dumps(spec, ensure_ascii=False, indent=1) + '\n')
    print('patched: code %d, figures %d, answers %d, explanations %d, two-answer %d'
          % (len(CODE), len(FIGURES), len(ANS), len(FIX_MCQ_EXP), len(SOLS)))


if __name__ == '__main__':
    main()
