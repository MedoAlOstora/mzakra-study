#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Restore the C# listings the OOP 2027 paper prints but the site was missing.

Mohamed caught Q22: the question refers to a class listing that never made it
onto the page. Going back to the two scan pages, 22 questions print a snippet
of their own; every one of them is restored here, inside its question, in the
site's code style (a ```csharp block, which the page renders as the code figure
with line numbers and colours).

The statements, names and order are the paper's; only the line breaks are
readable ones (the paper sets each listing on one line).
"""
import json
import os

SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONTENT = os.path.join(SITE, 'assets/js/content.js')

CODE = {
    22: """class Student
{
    public Student() : this("Unknown", 0) { }
    public Student(string name, double gpa) { Name = name; Gpa = gpa; }
    public string Name { get; set; }
    public double Gpa { get; set; }
}""",
    24: """class BankAccount
{
    public double Balance { get; private set; }
    public BankAccount(double balance) { Balance = balance; }
}""",
    25: """class AppSettings
{
    public static string Mode { get; private set; }
    static AppSettings() { Mode = "Production"; }
}""",
    27: """class Student
{
    public Student() { }
    public Student(string name) { }
    public Student(string name, double gpa) { }
}

Student s = new Student("Sara", 3.7);""",
    29: """class Teacher
{
    public string Name { get; set; }
    public void Teach(Student student)
    {
        Console.WriteLine($"{Name} teaches {student.Name}");
    }
}""",
    30: """class Student
{
    public Department Department { get; set; }
}

class Department
{
    public List<Student> Students { get; set; }
}""",
    31: """Employee e1 = new Employee("Ahmed");
Employee e2 = new Employee("Mona");
Department d1 = new Department("IT");
d1.AddEmployee(e1);
d1.AddEmployee(e2);""",
    35: """Address a1 = new Address("Cairo", "Nasr City");
Student s1 = new Student("Ahmed", a1);
Console.WriteLine(s1.StudentAddress.City);""",
    36: """class Car
{
    public string Model { get; set; }
    public Engine Engine { get; set; }
    public Car(string model, int hp)
    {
        Model = model;
        Engine = new Engine(hp);
    }
}""",
    43: """class A { public A(int x) { } }
class B : A { public B() { } }""",
    44: """class A { public A(int x) { Console.WriteLine(x); } }
class B : A { public B(int x) : base(x + 1) { Console.WriteLine(x); } }""",
    46: """class A { public void Show() { Console.Write("A"); } }
class B : A { public void Run() { base.Show(); Console.Write("B"); } }

new B().Run();""",
    47: """class Account { private int balance = 50; }
class Savings : Account { public int Read() { return balance; } }""",
    48: """class A { protected int n = 4; }
class B : A { public int Get() { return n + 3; } }

Console.WriteLine(new B().Get());""",
    49: """class A { public A() { Console.WriteLine(1); } }
class B : A { public B() { Console.WriteLine(2); } }
class C : B { public C() { Console.WriteLine(3); } }""",
    50: """sealed class Report { }
class SpecialReport : Report { }""",
    52: """abstract class Shape { }
class Circle : Shape { }""",
    53: """abstract class S { public abstract int Area(); }
class A : S { public override int Area() => 4; }
class B : S { public override int Area() => 7; }

S[] items = { new A(), new B(), new A() };
int total = 0;
foreach (S item in items) total += item.Area();""",
    54: """abstract class A { public virtual int Value() => 6; }
class B : A { }

Console.WriteLine(new B().Value());""",
    57: """abstract class Shape { public abstract int Area(); }
class Circle : Shape { /* insert member */ }""",
    59: """interface IPrint { void Print(); }
class FileItem : IPrint { public void Print() { } public void Save() { } }

IPrint p = new FileItem();""",
    60: """interface ITag { string Tag { get; } }
class A : ITag { public string Tag => "X"; }
class B : ITag { public string Tag => "Y"; }

ITag[] tags = { new B(), new A(), new B() };
foreach (ITag t in tags) Console.Write(t.Tag);""",
}


def main():
    src = open(CONTENT, encoding='utf-8').read()
    doc = json.loads(src[src.find('{'):src.rfind('}') + 1])
    sub = [s for s in doc['subjects'] if s['id'] == 'oop'][0]
    ex = [f for f in sub['finals'] if f['id'] == 'oop-2027'][0]

    added = 0
    for n, code in CODE.items():
        q = ex['questions'][n - 1]
        block = '\n\n```csharp\n' + code + '\n```'
        for lang in ('en', 'ar'):
            text = q['question'][lang]
            if '```' in text:
                continue
            q['question'][lang] = text.rstrip() + block
            added += 1

    # The paper's Q22 stem says this("Unknown", 0), with no leading colon.
    q22 = ex['questions'][21]
    for lang in ('en', 'ar'):
        q22['question'][lang] = q22['question'][lang].replace('`: this(', '`this(').replace('` : this(', '`this(')

    out = 'window.MZ_CONTENT = ' + json.dumps(doc, ensure_ascii=False, separators=(',', ':')) + ';\n'
    open(CONTENT, 'w', encoding='utf-8').write(out)
    print('listings restored: %d questions, %d texts' % (len(CODE), added))
    print('Q22 en first line:', q22['question']['en'].split('\n')[0])


if __name__ == '__main__':
    main()
