## 🧩 1️⃣ Basic Unpacking / Destructuring

| Concept                    | 🐍 Python                                      | 💛 JavaScript                                           |
| -------------------------- | --------------------------------------------- | ------------------------------------------------------ |
| **Tuple / List unpacking** | `name, age, country = ("Vansh", 22, "India")` | `const [name, age, country] = ["Vansh", 22, "India"];` |
| **Output**                 | `Vansh 22 India`                              | `Vansh 22 India`                                       |
| **Order matters**          | ✅ Yes (by position)                           | ✅ Yes (by position)                                    |

---

## 🧩 2️⃣ Unpacking too many / few values

| Case                  | 🐍 Python                                   | 💛 JavaScript                                           |
| --------------------- | ------------------------------------------ | ------------------------------------------------------ |
| **Too few variables** | `a, b = [1, 2, 3]  # ❌ Error`              | `const [a, b] = [1, 2, 3]; // ✅ Works, extras ignored` |
| **Catch-all / rest**  | `a, *rest = [1, 2, 3, 4]` → `rest=[2,3,4]` | `const [a, ...rest] = [1, 2, 3, 4];` → `rest=[2,3,4]`  |

---

## 🧩 3️⃣ Tuple vs List unpacking (Python only)

| Concept             | 🐍 Python        | 💛 JavaScript                        |
| ------------------- | --------------- | ----------------------------------- |
| **Tuple unpacking** | `x, y = (1, 2)` | JS doesn’t have tuples, uses arrays |
| **List unpacking**  | `x, y = [1, 2]` | `const [x, y] = [1, 2];`            |

---

## 🧩 4️⃣ Dict / Object unpacking

| Concept                        | 🐍 Python                       | 💛 JavaScript                                                  |
| ------------------------------ | ------------------------------ | ------------------------------------------------------------- |
| **Keys by default**            | `for k in person:` → keys only | `for (const k in person) console.log(k);`                     |
| **Values**                     | `for v in person.values():`    | `Object.values(person).forEach(v => ...)`                     |
| **Keys & values**              | `for k, v in person.items():`  | `Object.entries(person).forEach(([k, v]) => ...)`             |
| **Direct unpack (assignment)** | `name, age = person.values()`  | `const { name, age } = person;`                               |
| **Destructuring**              | ❌ No direct syntax             | ✅ Native: `const { name, age } = { name: "Vansh", age: 22 };` |

---

## 🧩 5️⃣ Merging

| Concept             | 🐍 Python              | 💛 JavaScript                     |
| ------------------- | --------------------- | -------------------------------- |
| **Lists**           | `merged = [*a, *b]`   | `const merged = [...a, ...b];`   |
| **Dicts / Objects** | `merged = {**a, **b}` | `const merged = { ...a, ...b };` |

---

## 🧩 6️⃣ Function arguments

| Concept         | 🐍 Python                                                        | 💛 JavaScript                                                       |
| --------------- | --------------------------------------------------------------- | ------------------------------------------------------------------ |
| **List unpack** | `def add(x, y, z): ...; add(*[1,2,3])`                          | `function add(x,y,z){...} add(...[1,2,3])`                         |
| **Dict unpack** | `def greet(name, age): ...; greet(**{"name":"Vansh","age":22})` | `function greet({name, age}){...}; greet({name:"Vansh", age:22});` |

---

## 🧩 7️⃣ Match / Destructuring (Advanced)

| Concept           | 🐍 Python 3.10+                                                 | 💛 JavaScript                                                |
| ----------------- | -------------------------------------------------------------- | ----------------------------------------------------------- |
| **Pattern match** | `python match person: case {"name": n, "age": a}: print(n, a)` | `js const { name: n, age: a } = person; console.log(n, a);` |

---

## ⚙️ Quick Summary Table

| Use Case           | Python Operator | JS Operator    | Works On        |
| ------------------ | --------------- | -------------- | --------------- |
| Unpack list/tuple  | `*`             | `...`          | Lists / Arrays  |
| Unpack dict/object | `**`            | `...`          | Dicts / Objects |
| Catch remaining    | `*rest`         | `...rest`      | Lists / Arrays  |
| Merge              | `{**a, **b}`    | `{...a, ...b}` | Dicts / Objects |

--- 

## 🧠 Some more tricks

| Concept             | 🐍 Python                          | 💛 JavaScript         |
| ------------------- | --------------------------------- | -------------------- |
| Multiple assignment | `a, b = 1, 2`                     | `[a, b] = [1, 2]`    |
| Swap values         | `a, b = b, a`                     | `[a, b] = [b, a]`    |
| Ignore values       | `a, _, c = ...`                   | `[a, , c] = ...`     |
| Rest operator       | `a, *rest = ...`                  | `[a, ...rest] = ...` |
| Unpack nested       | `a, (b, c) = ...`                 | `[a, [b, c]] = ...`  |
| Same value          | `x = y = z = 5`                   | `let x = y = z = 5`  |
| Spread in function  | `print(*args)` / `func(**kwargs)` | `func(...args)`      |
| Structural matching | `match {...}: case {"x": val}`    | `{x} = obj`          |

---

# ⚡ Python vs JS — Clean Comparison Table

| 🧩 **Concept**                      | 🐍 **Python Syntax**                                       | 💛 **JS Equivalent**                                  | 💡 **Why It’s Useful / What It Does**                                                                        |     |     |
| ---------------------------------- | --------------------------------------------------------- | ---------------------------------------------------- | ----------------------------------------------------------------------------------------------------------- | --- | --- |
| **Ternary Expression**             | `x if cond else y`                                        | `cond ? x : y`                                       | Inline `if-else` in a single line. Improves readability for simple decisions.                               |     |     |
| **Multiple Comparisons**           | `10 < x < 20`                                             | `x > 10 && x < 20`                                   | Chained comparisons — reads like English and avoids repeating the variable.                                 |     |     |
| **Walrus Operator (`:=`)**         | `if (n := len(lst)) > 0:`                                 | *(No direct equivalent)*                             | Assigns and uses a variable within the same expression — great for compact conditions or loops.             |     |     |
| **Enumerate in loops**             | `for i, v in enumerate(items):`                           | `items.forEach((v, i) => ...)`                       | Iterates with both **index** and **value**. Safer, cleaner, and avoids manual indexing (`range(len(...))`). |     |     |
| **Dictionary Merge (Python 3.9+)** | `merged = a \| b`  <br> `merged = a \|= b` *(in-place)*   | `{ ...a, ...b }`                                     | Combines two dicts easily without mutating originals. Overwrites duplicate keys cleanly.                    |
| **`any()` / `all()` checks**       | `any(x > 0 for x in nums)` <br>`all(x > 0 for x in nums)` | `nums.some(x => x > 0)` <br>`nums.every(x => x > 0)` | Elegant way to test if **any** or **all** elements match a condition — replaces loop-based checks.          |     |     |

---
