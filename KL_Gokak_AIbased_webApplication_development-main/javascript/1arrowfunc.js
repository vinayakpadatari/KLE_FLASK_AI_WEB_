// Part 1 – JavaScript Refresher
// 1. Arrow Functions
// What is it?

// Arrow functions are a shorter way of writing JavaScript functions. They allow us to write cleaner code and are commonly used in React applications, callbacks and asynchronous programming.


// Traditional function
function add(a, b) {
    return a + b;
}

// Arrow function
const addNumbers = (a, b) => {
    return a + b;
};

console.log(add(10, 20));
console.log(addNumbers(10, 20));

// Code explanation
// - const addNumbers creates a variable to store a function.
// - (a, b) represents the input parameters.
// - => represents the arrow function.
// - a + b is the operation performed.
// - return is implicit when an arrow function has a single expression without braces.

const greet = (name) => {
    return `Hello ${name}, welcome to AI training!`;
};

console.log(greet("Student"));


// Where is it used?
// - React event handlers.
// - Array operations.
// - API callbacks.
// - Asynchronous functions.