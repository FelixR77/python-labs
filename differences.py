# JavaScript: 

# const getName = () => {
#   let name = prompt("what is your name?");
#   return name;
# };

# Python: 

# def get_name():
#     name = input("what is your name? ")
#     return name 




# Write a method that reverses a string. Here’s the javascript:

# JavaScript:
# const reverseIt = () => {
#   let string = "a man, a plan, a canal, frenemies!";

#   let reverse = "";

#   for (let i=0; i < string.length; i++) {
#     reverse += string[string.length - (i+1)];
#   };

#   alert(reverse);
# };

# Python:
# def reverse_it():
#     string = "a man, a plan, a canal, frenemies!"
#     reverse = ""
#     for i in range(len(string)):
#     reverse += string[len(string) - (i+1)]
#     print(reverse)


# Write a method that swaps the values of two variables around. Here’s the javascript:

# JavaScript: 
# const swapEm = () => {
#   let a = 10;
#   let b = 30;
#   let temp;

#   temp = b;
#   b = a;
#   a = temp;

#   alert("a is now " + a + ", and b is now " + b);
# };

# Python:
# def swap_em():
#     a=10
#     b=30
#     temp=None

#     temp = b
#     b = a 
#     a = temp

#     print(f"a is now {a}, and b is now {b}")

# swap_em(): 

Write a method that multiplies all numbers in a given array/list and returns the final product. Here’s the javascript:

JavaScript:

const multiplyArray = (ary) => {
  if (ary.length == 0) { return 1; };

  let total = 1;
  // let total = ary[0];

  for (let i=0; i < ary.length; i++) {
    total = total * ary[i];
  };

  return total;
};

Python: 

def multiply_array(ary): 
    if len(ary)== 0:
        return 1

        total = 1;

        for num in ary:
            total = total * num
            return total


# Write a method that takes a number argument and returns “fizz” if the number is divisible by three, “buzz” if the number is divisible by five, and “fizzbuzz” if it’s divisible by both. Here’s the javascript:

# JavaScript:

# const fizzbuzzer = (x) => {
#   if( x%(3*5) == 0 ) {
#     return 'fizzbuzz'
#   } else if( x%3 == 0 ) {
#     return 'fizz'
#   } else if ( x%5 == 0 ) {
#     return 'buzz'
#   } else {
#     return 'archer'
#   }
# }

# Python: 
# def fizzbuzzer(x):
#     if x % (3 * 5) == 0:
#         return "fizzbuzz"
#     elif x % 3 == 0:
#         return "fizz"
#     elif x % 5 == 0:
#         return "buzz"
#     else:
#         return "archer"


# Write a method that finds the fibonacci number at the nth position and returns it. Here is the javascript:

# JavaScript:
# const nthFibonacciNumber = () => {
#   let fibs = [1, 1];
#   let num = prompt("which fibonacci number do you want?");

#   while (fibs.length < parseInt(num)) {
#     let length = fibs.length;
#     let nextFib = fibs[length - 2] + fibs[length - 1];
#     fibs.push(nextFib);
#   }

#   alert(fibs[fibs.length - 1] + " is the fibonacci number at position " + num);
# };


# Python: 
# def nth_fibonacci_number():
#     fibs = [1,1]
#     num = input("which fibonacci number do you want?")
#     num = int(num)
#     while len(fibs) < num:
#         length = len(fibs)
#         next_fib = fibs[length - 2] + fibs[length - 1]
#         fibs.append(next_fib)

#     print(f"{fibs[-1]} is the fibonacci number at position {num}")


# Write a method that searches through an array/list for a value and returns true or false depending on whether or not the value is present in the array/list. Here is the javascript:

# const searchArray = (array, value) => {
#   for(let i = 0; i < array.length-1; i++) {
#     if(array[i] == value) {
#       return true;
#       break;
#     }
#   }
#   return -1;
# };

# Python: 
# def search_array(array, value):
#     for i in range(len(array) - 1): 
#         if array[i] == value: 
#             return True
#         return -1
# print(search_array([1, 2, 3, 4], 3))  
# print(search_array([1, 2, 3, 4], 10))  


# Write a method that checks whether or not a string is a palindrome. Here is the javascript:

# const isPalindrome = (str) => {
#   for(let i = 0; i < str.length/2; i++){
#     if(str[i] != str[str.length-i-1]){
#       return false;
#       break;
#     }
#   }
#   return true;
# };

# python: 
# def is_palindrome(str):
#     for i in range(len(str) // 2):
#         if str[i] != str[len(str) - i - 1]:
#             return False
#     return True


# Write a method that checks whether or not an array/list has any duplicates. Here is the javascript:

# const hasDupes = (arr) => {
#   let obj = {};
#   for (i = 0; i < arr.length; i++) {
#     if(obj[arr[i]]) {
#       return true;
#     }
#     else {
#       obj[arr[i]] = true;
#     }
#   }
#   return false;
# };

# Python: 

# def has_dupes(arr):
#     obj = {}

#     for i in range(len(arr)):
#         if arr[i] in obj:
#             return True
#         else:
#             obj[arr[i]] = True

#     return False

