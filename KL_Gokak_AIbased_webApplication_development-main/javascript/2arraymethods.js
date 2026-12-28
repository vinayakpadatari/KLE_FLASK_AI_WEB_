// 2. Array Methods – map(), filter(), reduce()
// What is it?

// Array methods help us process collections of data without writing traditional loops. They are particularly useful when displaying, filtering and calculating information in web applications.
// A. map()
// Creates a new array by transforming every element.

const students = ["Arun", "Bala", "Charan"];
const names = students.map(student => student.toUpperCase());
console.log(names);


// Explanation:
// - students contains three names.
// - map() visits every element.
// - student.toUpperCase() converts each name into uppercase.
// - A new array is returned.


// ---------------------------------------------
// B. filter()
// Selects only elements that satisfy a condition.


const marks = [35, 45, 80, 90, 25, 70];
const passedStudents = marks.filter(mark => mark >= 40);
console.log(passedStudents);


// Explanation:
// - filter() checks every mark.
// - mark >= 40 is the condition.
// - Only elements satisfying the condition are returned.
// C. reduce()
// Combines all array elements into a single value.



const marks1 = [80, 90, 70, 60];
const total = marks1.reduce((sum, mark) => sum + mark, 0);
console.log(total);



// Explanation:
// - sum stores the accumulated value.
// - mark represents the current element.
// - 0 is the initial value.
// - Each mark is added to the accumulated total.
// Real-world application: Calculating total sales, filtering products, displaying student names and calculating average marks.



// 3. Destructuring
// What is it?

// Destructuring is a JavaScript feature that allows us to extract values from arrays and objects and store them in separate variables. It makes code shorter and easier to read.

// Sample code – Object destructuring

const student = {
    name: "Arun",
    age: 21,
    course: "Artificial Intelligence"
};

// Without destructuring
console.log(student.name);
console.log(student.age);

// With destructuring
const { name, age, course } = student;

console.log(name);
console.log(age);
console.log(course);


// Explanation
// - { name, age, course } extracts properties from an object.
// - [first, second, third] extracts values based on array positions.
// - We can directly use the extracted variables without repeatedly accessing the original object.
// Real-world application: React props, API responses, configuration objects and database records.


// Sample code – Array destructuring
const subjects = ["Python", "JavaScript", "React"];

const [first, second, third] = subjects;

console.log(first);
console.log(second);
console.log(third);


// Explanation
// - { name, age, course } extracts properties from an object.
// - [first, second, third] extracts values based on array positions.
// - We can directly use the extracted variables without repeatedly accessing the original object.
// Real-world application: React props, API responses, configuration objects and database records.