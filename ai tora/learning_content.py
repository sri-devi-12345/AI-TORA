from pathlib import Path


curricula = {
    "Python Programming": ("🐍", [
        'Python Foundations and Setup: Introduction to Python',
        'Python Foundations and Setup: Installing Python',
        'Python Foundations and Setup: Setting Up VS Code for Python',
        'Python Foundations and Setup: Your First Python Program',
        'Python Foundations and Setup: Python Syntax and Indentation',
        'Python Foundations and Setup: Comments and Documentation',
        'Python Foundations and Setup: Variables and Naming Rules',
        'Python Foundations and Setup: Python Data Types',
        'Python Foundations and Setup: Type Conversion',
        'Python Foundations and Setup: Taking User Input',
        'Python Syntax and Control Flow: Printing and Formatting Output',
        'Python Syntax and Control Flow: Arithmetic Operators',
        'Python Syntax and Control Flow: Comparison Operators',
        'Python Syntax and Control Flow: Logical Operators',
        'Python Syntax and Control Flow: Assignment and Membership Operators',
        'Python Syntax and Control Flow: Conditional Statements',
        'Python Syntax and Control Flow: Nested If Statements',
        'Python Syntax and Control Flow: For Loops',
        'Python Syntax and Control Flow: While Loops',
        'Python Syntax and Control Flow: Break, Continue and Pass',
        'Strings and Data Collections: The range() Function',
        'Strings and Data Collections: Strings and String Indexing',
        'Strings and Data Collections: String Slicing',
        'Strings and Data Collections: Common String Methods',
        'Strings and Data Collections: String Formatting with f-Strings',
        'Strings and Data Collections: Lists and List Operations',
        'Strings and Data Collections: List Slicing and Methods',
        'Strings and Data Collections: Tuples and Tuple Operations',
        'Strings and Data Collections: Sets and Set Operations',
        'Strings and Data Collections: Dictionaries and Key-Value Pairs',
        'Functions and Modular Programming: Nested Lists and Dictionaries',
        'Functions and Modular Programming: List Comprehensions',
        'Functions and Modular Programming: Functions and Function Calls',
        'Functions and Modular Programming: Function Parameters and Arguments',
        'Functions and Modular Programming: Return Values',
        'Functions and Modular Programming: Default and Keyword Arguments',
        'Functions and Modular Programming: Variable-Length Arguments',
        'Functions and Modular Programming: Variable Scope and Lifetime',
        'Functions and Modular Programming: Lambda Functions',
        'Functions and Modular Programming: Recursion',
        'Files, Exceptions and Data Handling: Modules and Imports',
        'Files, Exceptions and Data Handling: Creating Your Own Modules',
        'Files, Exceptions and Data Handling: Python Packages and pip',
        'Files, Exceptions and Data Handling: Virtual Environments',
        'Files, Exceptions and Data Handling: File Handling',
        'Files, Exceptions and Data Handling: Reading and Writing Text Files',
        'Files, Exceptions and Data Handling: Working with CSV and JSON',
        'Files, Exceptions and Data Handling: Exception Handling',
        'Files, Exceptions and Data Handling: Custom Exceptions',
        'Files, Exceptions and Data Handling: Object-Oriented Programming',
        'Object-Oriented and Advanced Python: Classes and Objects',
        'Object-Oriented and Advanced Python: Constructors and Instance Attributes',
        'Object-Oriented and Advanced Python: Inheritance',
        'Object-Oriented and Advanced Python: Polymorphism and Method Overriding',
        'Object-Oriented and Advanced Python: Encapsulation and Properties',
        'Object-Oriented and Advanced Python: Iterators and Generators',
        'Object-Oriented and Advanced Python: Decorators',
        'Object-Oriented and Advanced Python: Regular Expressions',
        'Object-Oriented and Advanced Python: Working with APIs and HTTP Requests',
        'Object-Oriented and Advanced Python: Testing Python Code with unittest',
    ]),

    "Java Programming": ("☕", [
        'Java Foundations and Environment: Introduction to Java',
        'Java Foundations and Environment: Features of Java',
        'Java Foundations and Environment: Installing the JDK',
        'Java Foundations and Environment: Understanding the JVM, JRE and JDK',
        'Java Foundations and Environment: Your First Java Program',
        'Java Foundations and Environment: Java Syntax and Code Structure',
        'Java Foundations and Environment: Variables and Constants',
        'Java Foundations and Environment: Primitive Data Types',
        'Java Foundations and Environment: Type Casting',
        'Java Foundations and Environment: Operators in Java',
        'Java Syntax, Types and Control Flow: Taking Input with Scanner',
        'Java Syntax, Types and Control Flow: Conditional Statements',
        'Java Syntax, Types and Control Flow: Nested Conditions and Switch',
        'Java Syntax, Types and Control Flow: For Loops',
        'Java Syntax, Types and Control Flow: While and Do-While Loops',
        'Java Syntax, Types and Control Flow: Break and Continue',
        'Java Syntax, Types and Control Flow: Arrays in Java',
        'Java Syntax, Types and Control Flow: Multidimensional Arrays',
        'Java Syntax, Types and Control Flow: Strings and String Methods',
        'Arrays, Strings and Methods: StringBuilder and StringBuffer',
        'Arrays, Strings and Methods: Methods and Parameters',
        'Arrays, Strings and Methods: Return Values and Method Overloading',
        'Arrays, Strings and Methods: Command-Line Arguments',
        'Arrays, Strings and Methods: Classes and Objects',
        'Arrays, Strings and Methods: Constructors',
        'Arrays, Strings and Methods: The this Keyword',
        'Arrays, Strings and Methods: Encapsulation and Access Modifiers',
        'Arrays, Strings and Methods: Static Members',
        'Object-Oriented Java: Inheritance',
        'Object-Oriented Java: Method Overriding',
        'Object-Oriented Java: Polymorphism',
        'Object-Oriented Java: Abstract Classes',
        'Object-Oriented Java: Interfaces',
        'Object-Oriented Java: Packages and Imports',
        'Object-Oriented Java: Exception Handling',
        'Object-Oriented Java: Custom Exceptions',
        'Object-Oriented Java: Wrapper Classes and Autoboxing',
        'Collections and Core APIs: Collections Framework',
        'Collections and Core APIs: ArrayList and LinkedList',
        'Collections and Core APIs: HashSet and TreeSet',
        'Collections and Core APIs: HashMap and TreeMap',
        'Collections and Core APIs: Generics',
        'Collections and Core APIs: File Handling',
        'Collections and Core APIs: Reading and Writing Files',
        'Collections and Core APIs: Lambda Expressions',
        'Collections and Core APIs: Functional Interfaces',
        'Advanced Java and Application Building: Stream API Basics',
        'Advanced Java and Application Building: Multithreading Fundamentals',
        'Advanced Java and Application Building: Thread Synchronisation',
        'Advanced Java and Application Building: Working with Dates and Times',
        'Advanced Java and Application Building: JDBC and Database Connectivity',
        'Advanced Java and Application Building: Unit Testing Fundamentals',
        'Advanced Java and Application Building: Debugging Java Programs',
        'Advanced Java and Application Building: Building a Small Java Application',
        'Advanced Java and Application Building: Introduction to Build Tools',
    ]),

    "C Programming": ("💻", [
        'C Foundations and Program Structure: Introduction to C Programming',
        'C Foundations and Program Structure: Installing a C Compiler',
        'C Foundations and Program Structure: Structure of a C Program',
        'C Foundations and Program Structure: Compiling and Running C Code',
        'C Foundations and Program Structure: Keywords and Identifiers',
        'C Foundations and Program Structure: Variables and Constants',
        'C Foundations and Program Structure: Fundamental Data Types',
        'C Foundations and Program Structure: Format Specifiers',
        'C Foundations and Program Structure: Input with scanf()',
        'C Foundations and Program Structure: Output with printf()',
        'Data Types, Operators and Decisions: Arithmetic Operators',
        'Data Types, Operators and Decisions: Relational and Logical Operators',
        'Data Types, Operators and Decisions: Increment and Decrement Operators',
        'Data Types, Operators and Decisions: Type Conversion and Casting',
        'Data Types, Operators and Decisions: Operator Precedence',
        'Data Types, Operators and Decisions: The if Statement',
        'Data Types, Operators and Decisions: Nested if and else-if',
        'Data Types, Operators and Decisions: The switch Statement',
        'Data Types, Operators and Decisions: The Conditional Operator',
        'Loops, Arrays and Strings: The for Loop',
        'Loops, Arrays and Strings: The while Loop',
        'Loops, Arrays and Strings: The do-while Loop',
        'Loops, Arrays and Strings: break and continue',
        'Loops, Arrays and Strings: Nested Loops',
        'Loops, Arrays and Strings: One-Dimensional Arrays',
        'Loops, Arrays and Strings: Multidimensional Arrays',
        'Loops, Arrays and Strings: Character Arrays and Strings',
        'Loops, Arrays and Strings: String Library Functions',
        'Functions and Program Organisation: Functions and Function Prototypes',
        'Functions and Program Organisation: Function Arguments and Return Values',
        'Functions and Program Organisation: Call by Value',
        'Functions and Program Organisation: Recursion',
        'Functions and Program Organisation: Storage Classes',
        'Functions and Program Organisation: Local and Global Variables',
        'Functions and Program Organisation: Pointers and Memory Addresses',
        'Functions and Program Organisation: Pointer Arithmetic',
        'Functions and Program Organisation: Pointers and Arrays',
        'Pointers and User-Defined Types: Pointers and Functions',
        'Pointers and User-Defined Types: Strings and Pointers',
        'Pointers and User-Defined Types: Structures',
        'Pointers and User-Defined Types: Nested Structures',
        'Pointers and User-Defined Types: Unions and Enumerations',
        'Pointers and User-Defined Types: Dynamic Memory Allocation',
        'Pointers and User-Defined Types: malloc(), calloc() and realloc()',
        'Pointers and User-Defined Types: free() and Memory Safety',
        'Pointers and User-Defined Types: File Handling',
        'Memory, Files and C Projects: Reading and Writing Files',
        'Memory, Files and C Projects: Preprocessor Directives',
        'Memory, Files and C Projects: Header Files and Macros',
        'Memory, Files and C Projects: Command-Line Arguments',
        'Memory, Files and C Projects: Function Pointers',
        'Memory, Files and C Projects: Bitwise Operators',
        'Memory, Files and C Projects: Common C Programming Errors',
        'Memory, Files and C Projects: Debugging and Testing C Programs',
        'Memory, Files and C Projects: Building a Small C Project',
    ]),

    "C++ Programming": ("⚙️", [
        'C++ Foundations and Program Structure: Introduction to C++',
        'C++ Foundations and Program Structure: Installing a C++ Compiler',
        'C++ Foundations and Program Structure: Structure of a C++ Program',
        'C++ Foundations and Program Structure: Compiling and Running C++ Code',
        'C++ Foundations and Program Structure: Variables and Fundamental Types',
        'C++ Foundations and Program Structure: Constants and Type Inference',
        'C++ Foundations and Program Structure: Input and Output Streams',
        'C++ Foundations and Program Structure: Operators and Expressions',
        'C++ Foundations and Program Structure: Conditional Statements',
        'C++ Foundations and Program Structure: Switch Statements',
        'Expressions, Conditions and Loops: For Loops',
        'Expressions, Conditions and Loops: While and Do-While Loops',
        'Expressions, Conditions and Loops: Functions and Return Values',
        'Expressions, Conditions and Loops: Function Overloading',
        'Expressions, Conditions and Loops: Default Arguments',
        'Expressions, Conditions and Loops: References and Pass by Reference',
        'Expressions, Conditions and Loops: Arrays and Multidimensional Arrays',
        'Expressions, Conditions and Loops: Strings and String Operations',
        'Expressions, Conditions and Loops: Pointers and Memory Addresses',
        'Functions, Arrays and Memory: Dynamic Memory Fundamentals',
        'Functions, Arrays and Memory: Classes and Objects',
        'Functions, Arrays and Memory: Access Specifiers',
        'Functions, Arrays and Memory: Constructors',
        'Functions, Arrays and Memory: Destructors',
        'Functions, Arrays and Memory: The this Pointer',
        'Functions, Arrays and Memory: Encapsulation',
        'Functions, Arrays and Memory: Static Class Members',
        'Functions, Arrays and Memory: Inheritance',
        'Classes and Object-Oriented Programming: Multiple Inheritance',
        'Classes and Object-Oriented Programming: Polymorphism',
        'Classes and Object-Oriented Programming: Virtual Functions',
        'Classes and Object-Oriented Programming: Abstract Classes',
        'Classes and Object-Oriented Programming: Operator Overloading',
        'Classes and Object-Oriented Programming: Function Templates',
        'Classes and Object-Oriented Programming: Class Templates',
        'Classes and Object-Oriented Programming: STL Containers',
        'Classes and Object-Oriented Programming: Vectors and Arrays',
        'Templates and Standard Library: Lists and Deques',
        'Templates and Standard Library: Maps and Sets',
        'Templates and Standard Library: Stacks and Queues',
        'Templates and Standard Library: Iterators',
        'Templates and Standard Library: STL Algorithms',
        'Templates and Standard Library: Exception Handling',
        'Templates and Standard Library: File Input and Output',
        'Templates and Standard Library: Namespaces',
        'Templates and Standard Library: Smart Pointers',
        'Modern C++ and Project Development: Move Semantics Basics',
        'Modern C++ and Project Development: Lambda Expressions',
        'Modern C++ and Project Development: Range-Based for Loops',
        'Modern C++ and Project Development: Modern C++ Features',
        'Modern C++ and Project Development: Debugging and Testing',
        'Modern C++ and Project Development: Building a Small C++ Project',
        'Modern C++ and Project Development: Code Organisation with Header Files',
        'Modern C++ and Project Development: Resource Management and RAII',
        'Modern C++ and Project Development: Introduction to C++ Concurrency',
    ]),

    "PHP Programming": ("🐘", [
        'PHP Foundations and Syntax: Introduction to PHP',
        'PHP Foundations and Syntax: How PHP Works on a Web Server',
        'PHP Foundations and Syntax: Installing PHP and Setting Up a Local Server',
        'PHP Foundations and Syntax: Your First PHP Script',
        'PHP Foundations and Syntax: PHP Tags and Syntax',
        'PHP Foundations and Syntax: Variables and Naming Rules',
        'PHP Foundations and Syntax: Data Types',
        'PHP Foundations and Syntax: Constants',
        'PHP Foundations and Syntax: Type Conversion',
        'Control Flow, Functions and Arrays: Operators and Expressions',
        'Control Flow, Functions and Arrays: Conditional Statements',
        'Control Flow, Functions and Arrays: Switch Statements',
        'Control Flow, Functions and Arrays: For and Foreach Loops',
        'Control Flow, Functions and Arrays: While and Do-While Loops',
        'Control Flow, Functions and Arrays: Functions',
        'Control Flow, Functions and Arrays: Function Parameters and Return Values',
        'Control Flow, Functions and Arrays: Arrays',
        'Control Flow, Functions and Arrays: Associative Arrays',
        'Strings, Forms and User Input: Multidimensional Arrays',
        'Strings, Forms and User Input: Common Array Functions',
        'Strings, Forms and User Input: String Operations',
        'Strings, Forms and User Input: Working with Numbers',
        'Strings, Forms and User Input: Date and Time Functions',
        'Strings, Forms and User Input: Superglobals',
        'Strings, Forms and User Input: Handling HTML Forms',
        'Strings, Forms and User Input: GET and POST Requests',
        'Web Requests, Sessions and Files: Form Validation',
        'Web Requests, Sessions and Files: Secure Output and HTML Escaping',
        'Web Requests, Sessions and Files: Including and Requiring Files',
        'Web Requests, Sessions and Files: Working with Sessions',
        'Web Requests, Sessions and Files: Cookies and User Preferences',
        'Web Requests, Sessions and Files: File Upload Basics',
        'Web Requests, Sessions and Files: Reading and Writing Files',
        'Web Requests, Sessions and Files: Exception Handling',
        'Object-Oriented PHP and Dependencies: Classes and Objects',
        'Object-Oriented PHP and Dependencies: Constructors and Destructors',
        'Object-Oriented PHP and Dependencies: Inheritance and Interfaces',
        'Object-Oriented PHP and Dependencies: Namespaces',
        'Object-Oriented PHP and Dependencies: Composer and Dependencies',
        'Object-Oriented PHP and Dependencies: Connecting to a Database',
        'Object-Oriented PHP and Dependencies: SQL Queries with PDO',
        'Object-Oriented PHP and Dependencies: Prepared Statements',
        'Databases, Security and APIs: Authentication Fundamentals',
        'Databases, Security and APIs: Password Hashing',
        'Databases, Security and APIs: Authorisation and Access Control',
        'Databases, Security and APIs: Preventing SQL Injection',
        'Databases, Security and APIs: API Requests and JSON Responses',
        'Databases, Security and APIs: REST API Fundamentals',
        'Databases, Security and APIs: Debugging and Error Handling',
        'Databases, Security and APIs: Testing PHP Applications',
    ]),

    "SQL": ("🗄️", [
        'Database and SQL Foundations: Introduction to Databases',
        'Database and SQL Foundations: Relational Database Concepts',
        'Database and SQL Foundations: Tables, Rows and Columns',
        'Database and SQL Foundations: Installing and Opening a Database Tool',
        'Database and SQL Foundations: Creating a Database',
        'Database and SQL Foundations: Creating Tables with CREATE TABLE',
        'Database and SQL Foundations: SQL Data Types',
        'Database and SQL Foundations: Inserting Data with INSERT',
        'Database and SQL Foundations: Retrieving Data with SELECT',
        'Database and SQL Foundations: Filtering Data with WHERE',
        'Writing and Filtering Queries: Comparison Operators',
        'Writing and Filtering Queries: AND, OR and NOT',
        'Writing and Filtering Queries: Sorting with ORDER BY',
        'Writing and Filtering Queries: Limiting Results',
        'Writing and Filtering Queries: Removing Duplicates with DISTINCT',
        'Writing and Filtering Queries: Updating Records',
        'Writing and Filtering Queries: Deleting Records Safely',
        'Writing and Filtering Queries: NULL Values and IS NULL',
        'Writing and Filtering Queries: LIKE and Wildcard Searches',
        'Writing and Filtering Queries: IN, BETWEEN and Range Filters',
        'Aggregations and Table Joins: Aggregate Functions',
        'Aggregations and Table Joins: GROUP BY',
        'Aggregations and Table Joins: Filtering Groups with HAVING',
        'Aggregations and Table Joins: INNER JOIN',
        'Aggregations and Table Joins: LEFT JOIN',
        'Aggregations and Table Joins: RIGHT JOIN and FULL JOIN Concepts',
        'Aggregations and Table Joins: Self Joins',
        'Aggregations and Table Joins: Joining Multiple Tables',
        'Aggregations and Table Joins: Subqueries',
        'Aggregations and Table Joins: Correlated Subqueries',
        'Subqueries and Database Design: Common Table Expressions',
        'Subqueries and Database Design: CASE Expressions',
        'Subqueries and Database Design: Primary Keys',
        'Subqueries and Database Design: Foreign Keys',
        'Subqueries and Database Design: UNIQUE, NOT NULL and CHECK Constraints',
        'Subqueries and Database Design: Database Normalisation',
        'Subqueries and Database Design: One-to-One, One-to-Many and Many-to-Many Relationships',
        'Subqueries and Database Design: Indexes and Query Performance',
        'Subqueries and Database Design: Views',
        'Subqueries and Database Design: Transactions',
        'Constraints, Transactions and Advanced SQL: ACID Properties',
        'Constraints, Transactions and Advanced SQL: COMMIT and ROLLBACK',
        'Constraints, Transactions and Advanced SQL: Stored Procedures Concepts',
        'Constraints, Transactions and Advanced SQL: Triggers and Their Uses',
        'Constraints, Transactions and Advanced SQL: Date and Time Functions',
        'Constraints, Transactions and Advanced SQL: String and Numeric Functions',
        'Constraints, Transactions and Advanced SQL: Window Functions',
        'Constraints, Transactions and Advanced SQL: ROW_NUMBER, RANK and DENSE_RANK',
        'Constraints, Transactions and Advanced SQL: SQL Injection and Parameterised Queries',
        'Constraints, Transactions and Advanced SQL: Database Backup and Recovery',
        'Database Platforms and Projects: SQLite Fundamentals',
        'Database Platforms and Projects: MySQL Fundamentals',
        'Database Platforms and Projects: PostgreSQL Fundamentals',
        'Database Platforms and Projects: Connecting SQL to Python',
        'Database Platforms and Projects: Designing a Database Mini-Project',
        'Database Platforms and Projects: Query Debugging and Optimisation',
        'Database Platforms and Projects: Building a Student Records Database',
        'Database Platforms and Projects: Database Security and Permissions',
        'Database Platforms and Projects: Writing Maintainable SQL',
        'Database Platforms and Projects: Capstone: Building a Complete Database',
    ]),
    
    "JavaScript": ("🟨", [
        'JavaScript Foundations and Syntax: Introduction to JavaScript',
        'JavaScript Foundations and Syntax: Setting Up the JavaScript Environment',
        'JavaScript Foundations and Syntax: Adding JavaScript to HTML',
        'JavaScript Foundations and Syntax: JavaScript Syntax and Statements',
        'JavaScript Foundations and Syntax: Variables with let, const, and var',
        'JavaScript Foundations and Syntax: Primitive Data Types',
        'JavaScript Foundations and Syntax: Type Conversion and Coercion',
        'JavaScript Foundations and Syntax: Operators and Expressions',
        'JavaScript Foundations and Syntax: Comparison and Logical Operators',
        'JavaScript Foundations and Syntax: Conditional Statements',
        'Control Flow, Functions and Arrays: Switch Statements',
        'Control Flow, Functions and Arrays: For Loops',
        'Control Flow, Functions and Arrays: While and Do-While Loops',
        'Control Flow, Functions and Arrays: Break and Continue',
        'Control Flow, Functions and Arrays: Functions and Parameters',
        'Control Flow, Functions and Arrays: Return Values',
        'Control Flow, Functions and Arrays: Arrow Functions',
        'Control Flow, Functions and Arrays: Function Scope',
        'Control Flow, Functions and Arrays: Global and Local Variables',
        'Control Flow, Functions and Arrays: Arrays and Array Methods',
        'Objects and Modern JavaScript: Multidimensional Arrays',
        'Objects and Modern JavaScript: Objects and Properties',
        'Objects and Modern JavaScript: Object Methods',
        'Objects and Modern JavaScript: Destructuring Arrays and Objects',
        'Objects and Modern JavaScript: Spread and Rest Operators',
        'Objects and Modern JavaScript: Template Literals',
        'Objects and Modern JavaScript: String Methods',
        'Objects and Modern JavaScript: Number and Math Methods',
        'Objects and Modern JavaScript: Date and Time',
        'DOM and Browser Interactions: Introduction to the DOM',
        'DOM and Browser Interactions: Selecting HTML Elements',
        'DOM and Browser Interactions: Changing HTML Content',
        'DOM and Browser Interactions: Changing CSS with JavaScript',
        'DOM and Browser Interactions: Creating and Removing Elements',
        'DOM and Browser Interactions: Event Listeners',
        'DOM and Browser Interactions: Mouse and Keyboard Events',
        'DOM and Browser Interactions: Form Events and Validation',
        'DOM and Browser Interactions: Working with Class Lists',
        'Asynchronous JavaScript and APIs: Introduction to JSON',
        'Asynchronous JavaScript and APIs: Parsing and Stringifying JSON',
        'Asynchronous JavaScript and APIs: Error Handling with try and catch',
        'Asynchronous JavaScript and APIs: Debugging JavaScript',
        'Asynchronous JavaScript and APIs: Callbacks',
        'Asynchronous JavaScript and APIs: Introduction to Promises',
        'Asynchronous JavaScript and APIs: Async and Await',
        'Asynchronous JavaScript and APIs: Fetching Data from APIs',
        'Asynchronous JavaScript and APIs: HTTP Requests and Responses',
        'Storage, Security and Projects: Local Storage',
        'Storage, Security and Projects: Session Storage',
        'Storage, Security and Projects: ES Modules and Imports',
        'Storage, Security and Projects: Object-Oriented JavaScript',
        'Storage, Security and Projects: Classes and Constructors',
        'Storage, Security and Projects: Inheritance and Encapsulation',
        'Storage, Security and Projects: JavaScript Security Basics',
        'Storage, Security and Projects: Testing JavaScript',
        'Storage, Security and Projects: Building an Interactive Web Project',
    ]), 
    "Web Development": ("🌐", [
        'Web Foundations and Internet Basics: Introduction to Web Development',
        'Web Foundations and Internet Basics: How the Internet Works',
        'Web Foundations and Internet Basics: Understanding Websites and Web Applications',
        'Web Foundations and Internet Basics: Client-Server Architecture',
        'Web Foundations and Internet Basics: Frontend and Backend Development',
        'Web Foundations and Internet Basics: Web Browsers and Rendering',
        'Web Foundations and Internet Basics: Domain Names and DNS',
        'Web Foundations and Internet Basics: Web Hosting Fundamentals',
        'Web Foundations and Internet Basics: HTTP and HTTPS',
        'Web Foundations and Internet Basics: Request and Response Cycle',
        'HTML Structure and Accessibility: HTML Document Structure',
        'HTML Structure and Accessibility: Semantic HTML',
        'HTML Structure and Accessibility: Headings, Paragraphs, and Text',
        'HTML Structure and Accessibility: Links and Navigation',
        'HTML Structure and Accessibility: Images and Media',
        'HTML Structure and Accessibility: Lists and Tables',
        'HTML Structure and Accessibility: HTML Forms',
        'HTML Structure and Accessibility: HTML Accessibility Basics',
        'HTML Structure and Accessibility: CSS Fundamentals',
        'HTML Structure and Accessibility: Selectors and Specificity',
        'CSS Layout and Responsive Design: Colors and Typography',
        'CSS Layout and Responsive Design: The Box Model',
        'CSS Layout and Responsive Design: Margins, Padding, and Borders',
        'CSS Layout and Responsive Design: Display and Positioning',
        'CSS Layout and Responsive Design: Flexbox Layout',
        'CSS Layout and Responsive Design: CSS Grid Layout',
        'CSS Layout and Responsive Design: Responsive Web Design',
        'CSS Layout and Responsive Design: Media Queries',
        'CSS Layout and Responsive Design: Mobile-First Design',
        'CSS Layout and Responsive Design: CSS Transitions and Animations',
        'JavaScript and Browser Tools: JavaScript Fundamentals for Websites',
        'JavaScript and Browser Tools: DOM Manipulation',
        'JavaScript and Browser Tools: Handling User Events',
        'JavaScript and Browser Tools: Form Validation',
        'JavaScript and Browser Tools: Browser Developer Tools',
        'JavaScript and Browser Tools: Version Control with Git',
        'JavaScript and Browser Tools: GitHub for Web Developers',
        'JavaScript and Browser Tools: Introduction to Backend Development',
        'JavaScript and Browser Tools: How Web Servers Work',
        'JavaScript and Browser Tools: Introduction to Python for the Web',
        'Backend Development and Databases: Introduction to Flask',
        'Backend Development and Databases: Creating Flask Routes',
        'Backend Development and Databases: Using HTML Templates',
        'Backend Development and Databases: Handling Form Submissions',
        'Backend Development and Databases: Connecting a Website to SQLite',
        'Backend Development and Databases: CRUD Operations in Web Apps',
        'Backend Development and Databases: Introduction to REST APIs',
        'Backend Development and Databases: Working with JSON Data',
        'Backend Development and Databases: Fetching API Data',
        'Backend Development and Databases: User Authentication Basics',
        'APIs, Security and Deployment: Sessions and Cookies',
        'APIs, Security and Deployment: Website Security Fundamentals',
        'APIs, Security and Deployment: Preventing Common Web Vulnerabilities',
        'APIs, Security and Deployment: SEO Fundamentals',
        'APIs, Security and Deployment: Web Performance Optimization',
        'APIs, Security and Deployment: Website Accessibility Testing',
        'APIs, Security and Deployment: Deploying a Website',
        'APIs, Security and Deployment: Testing and Debugging Web Apps',
        'APIs, Security and Deployment: Building a Full-Stack Website',
        'APIs, Security and Deployment: Final Web Development Project',
    ]), "Web Designing": ("🎨", [
        'Web Design Foundations and Principles: Introduction to Web Design',
        'Web Design Foundations and Principles: Web Design vs Web Development',
        'Web Design Foundations and Principles: Understanding Design Principles',
        'Web Design Foundations and Principles: Visual Hierarchy',
        'Web Design Foundations and Principles: Balance and Alignment',
        'Web Design Foundations and Principles: Contrast and Emphasis',
        'Web Design Foundations and Principles: Proximity and Repetition',
        'Web Design Foundations and Principles: Color Theory',
        'Web Design Foundations and Principles: Building a Color Palette',
        'Web Design Foundations and Principles: Color Accessibility',
        'Colour, Typography and Layout: Typography Fundamentals',
        'Colour, Typography and Layout: Choosing Font Combinations',
        'Colour, Typography and Layout: Font Size and Readability',
        'Colour, Typography and Layout: Spacing and White Space',
        'Colour, Typography and Layout: Layout Fundamentals',
        'Colour, Typography and Layout: Grid-Based Design',
        'Colour, Typography and Layout: Composition and Visual Flow',
        'Colour, Typography and Layout: Understanding Website Wireframes',
        'Colour, Typography and Layout: Low-Fidelity Wireframes',
        'Wireframes and Responsive Design: High-Fidelity Wireframes',
        'Wireframes and Responsive Design: Website Mockups',
        'Wireframes and Responsive Design: Introduction to Responsive Design',
        'Wireframes and Responsive Design: Designing for Mobile Screens',
        'Wireframes and Responsive Design: Designing for Tablet Screens',
        'Wireframes and Responsive Design: Designing for Desktop Screens',
        'Wireframes and Responsive Design: Navigation Design',
        'Wireframes and Responsive Design: Designing Website Headers',
        'Wireframes and Responsive Design: Designing Hero Sections',
        'Website Components and Visual Assets: Designing Content Sections',
        'Website Components and Visual Assets: Designing Cards and Panels',
        'Website Components and Visual Assets: Designing Forms',
        'Website Components and Visual Assets: Designing Buttons and Links',
        'Website Components and Visual Assets: Iconography and Visual Assets',
        'Website Components and Visual Assets: Image Selection and Cropping',
        'Website Components and Visual Assets: Using Illustrations Effectively',
        'Website Components and Visual Assets: Introduction to Figma',
        'Website Components and Visual Assets: Creating Frames in Figma',
        'Figma and Design Implementation: Working with Components',
        'Figma and Design Implementation: Reusable Design Systems',
        'Figma and Design Implementation: Designing with Auto Layout',
        'Figma and Design Implementation: Prototyping Website Interactions',
        'Figma and Design Implementation: Design Handoff Fundamentals',
        'Figma and Design Implementation: HTML Basics for Designers',
        'Figma and Design Implementation: CSS Basics for Designers',
        'Figma and Design Implementation: Turning Mockups into Web Pages',
        'Figma and Design Implementation: Accessibility in Web Design',
        'Accessibility, Testing and Portfolio: Designing for Different Abilities',
        'Accessibility, Testing and Portfolio: Usability Testing Basics',
        'Accessibility, Testing and Portfolio: Evaluating Website Designs',
        'Accessibility, Testing and Portfolio: Portfolio Website Design',
        'Accessibility, Testing and Portfolio: Redesigning an Existing Website',
        'Accessibility, Testing and Portfolio: Designing a Landing Page',
        'Accessibility, Testing and Portfolio: Designing a Dashboard',
        'Accessibility, Testing and Portfolio: Website Design Quality Checklist',
        'Accessibility, Testing and Portfolio: Final Website Design Project',
    ]),
    "App Development": ("📱", [
        'Mobile App Foundations and Planning: Introduction to App Development',
        'Mobile App Foundations and Planning: Types of Mobile Applications',
        'Mobile App Foundations and Planning: Native vs Web vs Hybrid Apps',
        'Mobile App Foundations and Planning: Understanding Mobile Operating Systems',
        'Mobile App Foundations and Planning: Android Development Overview',
        'Mobile App Foundations and Planning: iOS Development Overview',
        'Mobile App Foundations and Planning: Choosing an App Development Stack',
        'Mobile App Foundations and Planning: Installing Development Tools',
        'Mobile App Foundations and Planning: Understanding App Project Structure',
        'Mobile App Foundations and Planning: User Interface Fundamentals',
        'Mobile UI and User Interaction: Layouts and Screen Components',
        'Mobile UI and User Interaction: Text, Images, and Buttons',
        'Mobile UI and User Interaction: Handling User Interactions',
        'Mobile UI and User Interaction: Navigation Between Screens',
        'Mobile UI and User Interaction: Activity and Screen Lifecycles',
        'Mobile UI and User Interaction: Managing Application State',
        'Mobile UI and User Interaction: Input Fields and Form Validation',
        'Mobile UI and User Interaction: Displaying Lists of Data',
        'Mobile UI and User Interaction: Reusable UI Components',
        'Kotlin and Android Fundamentals: Responsive Mobile Layouts',
        'Kotlin and Android Fundamentals: Mobile UI Design Principles',
        'Kotlin and Android Fundamentals: Introduction to Kotlin',
        'Kotlin and Android Fundamentals: Kotlin Variables and Data Types',
        'Kotlin and Android Fundamentals: Kotlin Conditions and Loops',
        'Kotlin and Android Fundamentals: Kotlin Functions',
        'Kotlin and Android Fundamentals: Kotlin Classes and Objects',
        'Kotlin and Android Fundamentals: Kotlin Collections',
        'Kotlin and Android Fundamentals: Introduction to Android Studio',
        'Data, APIs and App Services: Creating Your First Android Project',
        'Data, APIs and App Services: Understanding Android Manifest',
        'Data, APIs and App Services: Working with Resources',
        'Data, APIs and App Services: Permissions and Privacy',
        'Data, APIs and App Services: Storing Data Locally',
        'Data, APIs and App Services: Using SQLite in Mobile Apps',
        'Data, APIs and App Services: Preferences and Settings Storage',
        'Data, APIs and App Services: Connecting Apps to APIs',
        'Data, APIs and App Services: Networking and JSON',
        'Testing, Security and Performance: Loading and Displaying Remote Data',
        'Testing, Security and Performance: Handling Network Errors',
        'Testing, Security and Performance: Authentication Fundamentals',
        'Testing, Security and Performance: Secure Session Management',
        'Testing, Security and Performance: Notifications and User Feedback',
        'Testing, Security and Performance: Background Tasks Overview',
        'Testing, Security and Performance: Mobile App Testing',
        'Testing, Security and Performance: Debugging Mobile Applications',
        'Testing, Security and Performance: Performance and Memory Basics',
        'Release and Mobile App Projects: Mobile App Accessibility',
        'Release and Mobile App Projects: App Security Fundamentals',
        'Release and Mobile App Projects: Preparing an App for Release',
        'Release and Mobile App Projects: App Signing and Build Types',
        'Release and Mobile App Projects: Publishing an App',
        'Release and Mobile App Projects: App Maintenance and Updates',
        'Release and Mobile App Projects: Building a Simple Notes App',
        'Release and Mobile App Projects: Building a Task Manager App',
        'Release and Mobile App Projects: Final Mobile App Project',
    ]),
    "UI/UX Design": ("🖌️", [
        'UI/UX Foundations and User Research: Introduction to UI and UX',
        'UI/UX Foundations and User Research: UI Design vs UX Design',
        'UI/UX Foundations and User Research: The Human-Centered Design Process',
        'UI/UX Foundations and User Research: Understanding User Needs',
        'UI/UX Foundations and User Research: User Research Fundamentals',
        'UI/UX Foundations and User Research: Writing User Interview Questions',
        'UI/UX Foundations and User Research: Conducting User Interviews',
        'UI/UX Foundations and User Research: Surveys and Questionnaires',
        'UI/UX Foundations and User Research: Creating User Personas',
        'Understanding Users and Their Journeys: Building Empathy Maps',
        'Understanding Users and Their Journeys: Defining User Problems',
        'Understanding Users and Their Journeys: Writing Problem Statements',
        'Understanding Users and Their Journeys: User Journey Mapping',
        'Understanding Users and Their Journeys: Information Architecture',
        'Understanding Users and Their Journeys: Organizing Content and Navigation',
        'Understanding Users and Their Journeys: Card Sorting',
        'Understanding Users and Their Journeys: User Flows',
        'Understanding Users and Their Journeys: Task Flows',
        'Information Architecture and Wireframing: Sketching Interface Ideas',
        'Information Architecture and Wireframing: Low-Fidelity Wireframes',
        'Information Architecture and Wireframing: High-Fidelity Wireframes',
        'Information Architecture and Wireframing: Prototyping Fundamentals',
        'Information Architecture and Wireframing: Interactive Prototypes',
        'Information Architecture and Wireframing: Introduction to Figma',
        'Information Architecture and Wireframing: Frames, Layers, and Components',
        'Information Architecture and Wireframing: Reusable Components',
        'Interface Design and Prototyping: Auto Layout Fundamentals',
        'Interface Design and Prototyping: Design Tokens and Styles',
        'Interface Design and Prototyping: Color and Contrast',
        'Interface Design and Prototyping: Typography for Interfaces',
        'Interface Design and Prototyping: Spacing and Layout Systems',
        'Interface Design and Prototyping: Buttons and Form Controls',
        'Interface Design and Prototyping: Designing Navigation Systems',
        'Interface Design and Prototyping: Designing Mobile Interfaces',
        'Usability, Accessibility and Iteration: Designing Responsive Interfaces',
        'Usability, Accessibility and Iteration: Accessibility and Inclusive Design',
        'Usability, Accessibility and Iteration: Usability Heuristics',
        'Usability, Accessibility and Iteration: Usability Testing',
        'Usability, Accessibility and Iteration: Planning a Usability Test',
        'Usability, Accessibility and Iteration: Observing User Behavior',
        'Usability, Accessibility and Iteration: Analyzing Test Results',
        'Usability, Accessibility and Iteration: Iterating on Design Feedback',
        'Design Systems and Case Studies: Microinteractions and Feedback',
        'Design Systems and Case Studies: Empty, Loading, and Error States',
        'Design Systems and Case Studies: Design Systems Fundamentals',
        'Design Systems and Case Studies: Developer Handoff',
        'Design Systems and Case Studies: UX Writing Fundamentals',
        'Design Systems and Case Studies: Measuring User Experience',
        'Design Systems and Case Studies: Building a UI/UX Case Study',
        'Design Systems and Case Studies: Final Interface Design Project',
    ]),
    "Artificial Intelligence": ("🤖", [
        'AI Foundations and Core Concepts: Introduction to Artificial Intelligence',
        'AI Foundations and Core Concepts: History and Evolution of AI',
        'AI Foundations and Core Concepts: AI in Everyday Life',
        'AI Foundations and Core Concepts: Types of Artificial Intelligence',
        'AI Foundations and Core Concepts: Narrow AI and General AI',
        'AI Foundations and Core Concepts: AI vs Machine Learning vs Deep Learning',
        'AI Foundations and Core Concepts: Applications of AI',
        'AI Foundations and Core Concepts: Ethics and Responsible AI',
        'AI Foundations and Core Concepts: Limitations of AI Systems',
        'AI Foundations and Core Concepts: Introduction to Intelligent Agents',
        'Intelligent Agents and Problem Solving: Agent Environments',
        'Intelligent Agents and Problem Solving: Problem Solving in AI',
        'Intelligent Agents and Problem Solving: State-Space Search',
        'Intelligent Agents and Problem Solving: Breadth-First Search',
        'Intelligent Agents and Problem Solving: Depth-First Search',
        'Intelligent Agents and Problem Solving: Uniform-Cost Search',
        'Intelligent Agents and Problem Solving: Heuristic Search',
        'Intelligent Agents and Problem Solving: A-Star Search',
        'Intelligent Agents and Problem Solving: Adversarial Search',
        'Intelligent Agents and Problem Solving: Minimax Algorithm',
        'Search Algorithms and Knowledge Representation: Knowledge Representation',
        'Search Algorithms and Knowledge Representation: Logic in Artificial Intelligence',
        'Search Algorithms and Knowledge Representation: Rule-Based Systems',
        'Search Algorithms and Knowledge Representation: Expert Systems',
        'Search Algorithms and Knowledge Representation: Inference Engines',
        'Search Algorithms and Knowledge Representation: Introduction to Probability in AI',
        'Search Algorithms and Knowledge Representation: Reasoning Under Uncertainty',
        'Search Algorithms and Knowledge Representation: Introduction to Machine Learning',
        'Search Algorithms and Knowledge Representation: Supervised Learning',
        'Search Algorithms and Knowledge Representation: Unsupervised Learning',
        'Reasoning and Machine Learning: Reinforcement Learning',
        'Reasoning and Machine Learning: Training and Testing Data',
        'Reasoning and Machine Learning: Features and Labels',
        'Reasoning and Machine Learning: Model Evaluation Basics',
        'Reasoning and Machine Learning: Introduction to Neural Networks',
        'Reasoning and Machine Learning: Neurons and Activation Functions',
        'Reasoning and Machine Learning: Introduction to Deep Learning',
        'Reasoning and Machine Learning: Natural Language Processing',
        'Reasoning and Machine Learning: Text Processing Fundamentals',
        'Reasoning and Machine Learning: Introduction to Computer Vision',
        'Neural Networks and AI Applications: Image Classification Basics',
        'Neural Networks and AI Applications: Speech Recognition Fundamentals',
        'Neural Networks and AI Applications: Recommendation Systems',
        'Neural Networks and AI Applications: Generative AI Fundamentals',
        'Neural Networks and AI Applications: Large Language Models',
        'Neural Networks and AI Applications: Prompt Engineering Fundamentals',
        'Neural Networks and AI Applications: Retrieval-Augmented Generation',
        'Neural Networks and AI Applications: AI APIs and Applications',
        'Neural Networks and AI Applications: Building a Simple AI Assistant',
        'Neural Networks and AI Applications: AI Hallucinations and Verification',
        'Generative AI, Responsible AI and Projects: Bias and Fairness in AI',
        'Generative AI, Responsible AI and Projects: Privacy and Data Protection',
        'Generative AI, Responsible AI and Projects: AI Safety and Human Oversight',
        'Generative AI, Responsible AI and Projects: Evaluating AI Outputs',
        'Generative AI, Responsible AI and Projects: Deploying AI Applications',
        'Generative AI, Responsible AI and Projects: AI Project Planning',
        'Generative AI, Responsible AI and Projects: Final AI Application Project',
        'Generative AI, Responsible AI and Projects: Future Trends in Artificial Intelligence',
        'Generative AI, Responsible AI and Projects: AI Career Paths',
        'Generative AI, Responsible AI and Projects: Capstone: Design an AI Solution',
    ]),
    
    "Machine Learning": ("🧠", [
        'Machine Learning Foundations: Introduction to Machine Learning',
        'Machine Learning Foundations: AI vs Machine Learning vs Deep Learning',
        'Machine Learning Foundations: Real-World Applications of Machine Learning',
        'Machine Learning Foundations: Types of Machine Learning',
        'Machine Learning Foundations: Supervised Learning Fundamentals',
        'Machine Learning Foundations: Unsupervised Learning Fundamentals',
        'Machine Learning Foundations: Reinforcement Learning Fundamentals',
        'Machine Learning Foundations: Introduction to Python for Machine Learning',
        'Machine Learning Foundations: Setting Up a Machine Learning Environment',
        'Machine Learning Foundations: NumPy Fundamentals',
        'Python Tools and Data Preparation: Pandas Fundamentals',
        'Python Tools and Data Preparation: Data Visualization with Matplotlib',
        'Python Tools and Data Preparation: Understanding Datasets',
        'Python Tools and Data Preparation: Collecting Data for ML',
        'Python Tools and Data Preparation: Data Cleaning Fundamentals',
        'Python Tools and Data Preparation: Handling Missing Values',
        'Python Tools and Data Preparation: Removing Duplicate Records',
        'Python Tools and Data Preparation: Detecting Outliers',
        'Python Tools and Data Preparation: Encoding Categorical Data',
        'Python Tools and Data Preparation: Feature Scaling and Normalization',
        'Feature Engineering and Data Splitting: Feature Engineering',
        'Feature Engineering and Data Splitting: Feature Selection',
        'Feature Engineering and Data Splitting: Training, Validation, and Test Sets',
        'Feature Engineering and Data Splitting: Avoiding Data Leakage',
        'Feature Engineering and Data Splitting: Introduction to Regression',
        'Feature Engineering and Data Splitting: Simple Linear Regression',
        'Feature Engineering and Data Splitting: Multiple Linear Regression',
        'Feature Engineering and Data Splitting: Polynomial Regression',
        'Feature Engineering and Data Splitting: Regression Evaluation Metrics',
        'Feature Engineering and Data Splitting: Introduction to Classification',
        'Regression and Classification: Logistic Regression',
        'Regression and Classification: K-Nearest Neighbors',
        'Regression and Classification: Decision Trees',
        'Regression and Classification: Random Forests',
        'Regression and Classification: Support Vector Machines',
        'Regression and Classification: Naive Bayes Classification',
        'Regression and Classification: Classification Evaluation Metrics',
        'Regression and Classification: Confusion Matrices',
        'Regression and Classification: Precision, Recall, and F1 Score',
        'Regression and Classification: Introduction to Clustering',
        'Clustering and Model Evaluation: K-Means Clustering',
        'Clustering and Model Evaluation: Hierarchical Clustering',
        'Clustering and Model Evaluation: Dimensionality Reduction',
        'Clustering and Model Evaluation: Principal Component Analysis',
        'Clustering and Model Evaluation: Introduction to Ensemble Learning',
        'Clustering and Model Evaluation: Bagging and Boosting',
        'Clustering and Model Evaluation: Gradient Boosting Fundamentals',
        'Clustering and Model Evaluation: Introduction to Neural Networks',
        'Clustering and Model Evaluation: Training Neural Networks',
        'Clustering and Model Evaluation: Overfitting and Underfitting',
        'Neural Networks, Deployment and Projects: Bias-Variance Tradeoff',
        'Neural Networks, Deployment and Projects: Regularization Techniques',
        'Neural Networks, Deployment and Projects: Cross-Validation',
        'Neural Networks, Deployment and Projects: Hyperparameter Tuning',
        'Neural Networks, Deployment and Projects: Introduction to Scikit-Learn',
        'Neural Networks, Deployment and Projects: Building an End-to-End ML Pipeline',
        'Neural Networks, Deployment and Projects: Saving and Loading ML Models',
        'Neural Networks, Deployment and Projects: Deploying a Machine Learning Model',
        'Neural Networks, Deployment and Projects: Monitoring Model Performance',
        'Neural Networks, Deployment and Projects: Final Machine Learning Project',
    ]),

    "Computer Science": ("💻", [
        'Computer Science and Computing Foundations: Introduction to Computer Science',
        'Computer Science and Computing Foundations: History of Computing',
        'Computer Science and Computing Foundations: Generations of Computers',
        'Computer Science and Computing Foundations: Types of Computers',
        'Computer Science and Computing Foundations: Computer Hardware Fundamentals',
        'Computer Science and Computing Foundations: Computer Software Fundamentals',
        'Computer Science and Computing Foundations: Input and Output Devices',
        'Computer Science and Computing Foundations: Computer Memory Fundamentals',
        'Computer Science and Computing Foundations: RAM, ROM, and Cache Memory',
        'Computer Science and Computing Foundations: Storage Devices and Technologies',
        'Number Systems and Digital Logic: Number Systems',
        'Number Systems and Digital Logic: Binary Number System',
        'Number Systems and Digital Logic: Decimal and Hexadecimal Systems',
        'Number Systems and Digital Logic: Number System Conversions',
        'Number Systems and Digital Logic: Binary Arithmetic',
        'Number Systems and Digital Logic: Boolean Algebra',
        'Number Systems and Digital Logic: Logic Gates',
        'Number Systems and Digital Logic: Truth Tables',
        'Number Systems and Digital Logic: Combinational Logic Circuits',
        'Number Systems and Digital Logic: Sequential Logic Circuits',
        'Computer Architecture and Operating Systems: Introduction to Computer Architecture',
        'Computer Architecture and Operating Systems: CPU Components and Functions',
        'Computer Architecture and Operating Systems: Instruction Execution Cycle',
        'Computer Architecture and Operating Systems: Registers and Buses',
        'Computer Architecture and Operating Systems: Introduction to Operating Systems',
        'Computer Architecture and Operating Systems: Types of Operating Systems',
        'Computer Architecture and Operating Systems: Processes and Threads',
        'Computer Architecture and Operating Systems: Process Scheduling',
        'Computer Architecture and Operating Systems: Memory Management',
        'Computer Architecture and Operating Systems: Virtual Memory',
        'Networks and Database Fundamentals: File Systems',
        'Networks and Database Fundamentals: Introduction to Computer Networks',
        'Networks and Database Fundamentals: Network Topologies',
        'Networks and Database Fundamentals: OSI Reference Model',
        'Networks and Database Fundamentals: TCP/IP Model',
        'Networks and Database Fundamentals: IP Addresses and Subnets',
        'Networks and Database Fundamentals: Routing and Switching',
        'Networks and Database Fundamentals: DNS and Domain Names',
        'Networks and Database Fundamentals: Introduction to Databases',
        'Networks and Database Fundamentals: Relational Database Fundamentals',
        'Algorithms, Programming and Software Engineering: Database Keys and Relationships',
        'Algorithms, Programming and Software Engineering: Introduction to Algorithms',
        'Algorithms, Programming and Software Engineering: Algorithm Design Basics',
        'Algorithms, Programming and Software Engineering: Time Complexity Fundamentals',
        'Algorithms, Programming and Software Engineering: Space Complexity Fundamentals',
        'Algorithms, Programming and Software Engineering: Big-O Notation',
        'Algorithms, Programming and Software Engineering: Introduction to Programming Languages',
        'Algorithms, Programming and Software Engineering: Compiled vs Interpreted Languages',
        'Algorithms, Programming and Software Engineering: Programming Paradigms',
        'Algorithms, Programming and Software Engineering: Object-Oriented Programming',
        'Security, AI and Capstone Project: Functional Programming Basics',
        'Security, AI and Capstone Project: Data Structures Overview',
        'Security, AI and Capstone Project: Software Engineering Fundamentals',
        'Security, AI and Capstone Project: Software Development Life Cycle',
        'Security, AI and Capstone Project: Software Testing Fundamentals',
        'Security, AI and Capstone Project: Version Control with Git',
        'Security, AI and Capstone Project: Cybersecurity Fundamentals',
        'Security, AI and Capstone Project: Introduction to Artificial Intelligence',
        'Security, AI and Capstone Project: Ethics in Computing',
        'Security, AI and Capstone Project: Final Computer Science Project',
    ]),

    "Data Structures": ("🗂️", [
        'Data Structures Foundations and Complexity: Introduction to Data Structures',
        'Data Structures Foundations and Complexity: Why Data Structures Matter',
        'Data Structures Foundations and Complexity: Abstract Data Types',
        'Data Structures Foundations and Complexity: Time and Space Complexity',
        'Data Structures Foundations and Complexity: Big-O Notation',
        'Data Structures Foundations and Complexity: Best, Average, and Worst Cases',
        'Data Structures Foundations and Complexity: Introduction to Arrays',
        'Data Structures Foundations and Complexity: Array Traversal',
        'Data Structures Foundations and Complexity: Array Insertion and Deletion',
        'Data Structures Foundations and Complexity: Searching in Arrays',
        'Arrays, Strings and Linked Lists: Two-Dimensional Arrays',
        'Arrays, Strings and Linked Lists: Introduction to Strings',
        'Arrays, Strings and Linked Lists: String Operations',
        'Arrays, Strings and Linked Lists: Introduction to Linked Lists',
        'Arrays, Strings and Linked Lists: Singly Linked Lists',
        'Arrays, Strings and Linked Lists: Doubly Linked Lists',
        'Arrays, Strings and Linked Lists: Circular Linked Lists',
        'Arrays, Strings and Linked Lists: Linked List Insertion',
        'Arrays, Strings and Linked Lists: Linked List Deletion',
        'Stacks, Queues and Hash Tables: Reversing a Linked List',
        'Stacks, Queues and Hash Tables: Introduction to Stacks',
        'Stacks, Queues and Hash Tables: Stack Operations',
        'Stacks, Queues and Hash Tables: Stack Implementations',
        'Stacks, Queues and Hash Tables: Applications of Stacks',
        'Stacks, Queues and Hash Tables: Balanced Parentheses Checking',
        'Stacks, Queues and Hash Tables: Introduction to Queues',
        'Stacks, Queues and Hash Tables: Queue Operations',
        'Stacks, Queues and Hash Tables: Circular Queues',
        'Trees and Tree Algorithms: Priority Queues',
        'Trees and Tree Algorithms: Deque Data Structure',
        'Trees and Tree Algorithms: Queue Implementations',
        'Trees and Tree Algorithms: Introduction to Hash Tables',
        'Trees and Tree Algorithms: Hash Functions',
        'Trees and Tree Algorithms: Collision Handling',
        'Trees and Tree Algorithms: Introduction to Trees',
        'Trees and Tree Algorithms: Tree Terminology',
        'Trees and Tree Algorithms: Binary Trees',
        'Heaps, Graphs and Traversal: Binary Search Trees',
        'Heaps, Graphs and Traversal: Tree Traversal Algorithms',
        'Heaps, Graphs and Traversal: Insertion in Binary Search Trees',
        'Heaps, Graphs and Traversal: Deletion in Binary Search Trees',
        'Heaps, Graphs and Traversal: Balanced Trees Overview',
        'Heaps, Graphs and Traversal: Introduction to Heaps',
        'Heaps, Graphs and Traversal: Min-Heaps and Max-Heaps',
        'Heaps, Graphs and Traversal: Heap Operations',
        'Heaps, Graphs and Traversal: Introduction to Graphs',
        'Sorting Algorithms and Projects: Graph Representations',
        'Sorting Algorithms and Projects: Breadth-First Search',
        'Sorting Algorithms and Projects: Depth-First Search',
        'Sorting Algorithms and Projects: Shortest Path Fundamentals',
        'Sorting Algorithms and Projects: Introduction to Sorting Algorithms',
        'Sorting Algorithms and Projects: Bubble, Selection, and Insertion Sort',
        'Sorting Algorithms and Projects: Merge Sort',
        'Sorting Algorithms and Projects: Quick Sort',
        'Sorting Algorithms and Projects: Final Data Structures Project',
    ]),

    "Cyber Security": ("🔐", [
        'Cybersecurity Foundations and Risk: Introduction to Cybersecurity',
        'Cybersecurity Foundations and Risk: Cybersecurity vs Information Security',
        'Cybersecurity Foundations and Risk: The CIA Triad',
        'Cybersecurity Foundations and Risk: Common Cyber Threats',
        'Cybersecurity Foundations and Risk: Threats, Vulnerabilities, and Risks',
        'Cybersecurity Foundations and Risk: Security Policies and Best Practices',
        'Cybersecurity Foundations and Risk: Introduction to Ethical Hacking',
        'Cybersecurity Foundations and Risk: Legal and Ethical Boundaries',
        'Cybersecurity Foundations and Risk: Security Lab Setup',
        'Cybersecurity Foundations and Risk: Networking Fundamentals for Security',
        'Networking and Cryptography: IP Addresses and Ports',
        'Networking and Cryptography: TCP, UDP, and Common Protocols',
        'Networking and Cryptography: DNS Security Fundamentals',
        'Networking and Cryptography: Firewalls and Network Filtering',
        'Networking and Cryptography: Introduction to Cryptography',
        'Networking and Cryptography: Encryption and Decryption',
        'Networking and Cryptography: Symmetric Encryption',
        'Networking and Cryptography: Asymmetric Encryption',
        'Networking and Cryptography: Hashing Fundamentals',
        'Identity, Access and System Security: Digital Signatures and Certificates',
        'Identity, Access and System Security: Public Key Infrastructure',
        'Identity, Access and System Security: Authentication and Authorization',
        'Identity, Access and System Security: Multi-Factor Authentication',
        'Identity, Access and System Security: Password Security',
        'Identity, Access and System Security: Access Control Models',
        'Identity, Access and System Security: Operating System Security',
        'Identity, Access and System Security: File Permissions and Least Privilege',
        'Identity, Access and System Security: Patch Management',
        'Malware, Social Engineering and Web Security: Malware and Ransomware Awareness',
        'Malware, Social Engineering and Web Security: Phishing and Social Engineering',
        'Malware, Social Engineering and Web Security: Email Security',
        'Malware, Social Engineering and Web Security: Web Application Security',
        'Malware, Social Engineering and Web Security: Understanding SQL Injection',
        'Malware, Social Engineering and Web Security: Preventing SQL Injection',
        'Malware, Social Engineering and Web Security: Cross-Site Scripting Fundamentals',
        'Malware, Social Engineering and Web Security: Cross-Site Request Forgery',
        'Malware, Social Engineering and Web Security: Secure Session Management',
        'Secure Development and Cloud Protection: HTTPS and TLS Fundamentals',
        'Secure Development and Cloud Protection: Secure Coding Principles',
        'Secure Development and Cloud Protection: Input Validation and Output Encoding',
        'Secure Development and Cloud Protection: API Security Fundamentals',
        'Secure Development and Cloud Protection: Cloud Security Basics',
        'Secure Development and Cloud Protection: Wireless Network Security',
        'Secure Development and Cloud Protection: Mobile Device Security',
        'Secure Development and Cloud Protection: Data Privacy and Protection',
        'Secure Development and Cloud Protection: Backups and Disaster Recovery',
        'Monitoring, Incident Response and Projects: Security Monitoring and Logging',
        'Monitoring, Incident Response and Projects: Incident Response Fundamentals',
        'Monitoring, Incident Response and Projects: Digital Forensics Introduction',
        'Monitoring, Incident Response and Projects: Vulnerability Assessment Basics',
        'Monitoring, Incident Response and Projects: Security Testing in Authorized Labs',
        'Monitoring, Incident Response and Projects: Risk Assessment and Management',
        'Monitoring, Incident Response and Projects: Security Awareness Training',
        'Monitoring, Incident Response and Projects: Building a Personal Security Checklist',
        'Monitoring, Incident Response and Projects: Final Cybersecurity Defense Project',
    ]),

    "Prompt Making": ("✍️", [
        'Prompt Engineering Foundations: Introduction to Prompt Engineering',
        'Prompt Engineering Foundations: How Large Language Models Work',
        'Prompt Engineering Foundations: Understanding Tokens and Context Windows',
        'Prompt Engineering Foundations: Writing Clear Instructions',
        'Prompt Engineering Foundations: Defining the Goal of a Prompt',
        'Prompt Engineering Foundations: Adding Context to Prompts',
        'Prompt Engineering Foundations: Specifying Output Formats',
        'Prompt Engineering Foundations: Using Constraints Effectively',
        'Prompt Engineering Foundations: Role and Persona Prompting',
        'Prompt Structure and Core Techniques: Audience-Aware Prompting',
        'Prompt Structure and Core Techniques: Zero-Shot Prompting',
        'Prompt Structure and Core Techniques: One-Shot Prompting',
        'Prompt Structure and Core Techniques: Few-Shot Prompting',
        'Prompt Structure and Core Techniques: Step-by-Step Reasoning Requests',
        'Prompt Structure and Core Techniques: Breaking Complex Tasks into Steps',
        'Prompt Structure and Core Techniques: Prompt Templates',
        'Prompt Structure and Core Techniques: Using Variables in Prompt Templates',
        'Prompt Structure and Core Techniques: Structured Output with JSON',
        'Prompts for Common Tasks: Generating Tables and Lists',
        'Prompts for Common Tasks: Summarization Prompts',
        'Prompts for Common Tasks: Question-Answering Prompts',
        'Prompts for Common Tasks: Translation and Language Prompts',
        'Prompts for Common Tasks: Creative Writing Prompts',
        'Prompts for Common Tasks: Coding Assistant Prompts',
        'Prompts for Common Tasks: Debugging Prompts',
        'Prompts for Common Tasks: Data Analysis Prompts',
        'Advanced Prompt Workflows and Tools: Research Assistance Prompts',
        'Advanced Prompt Workflows and Tools: Image Generation Prompt Basics',
        'Advanced Prompt Workflows and Tools: Describing Visual Composition',
        'Advanced Prompt Workflows and Tools: Specifying Lighting and Style',
        'Advanced Prompt Workflows and Tools: Iterative Prompt Refinement',
        'Advanced Prompt Workflows and Tools: Comparing Prompt Variations',
        'Advanced Prompt Workflows and Tools: Testing Prompt Quality',
        'Advanced Prompt Workflows and Tools: Building Evaluation Criteria',
        'Prompt Quality, Safety and Reliability: Reducing Ambiguous Instructions',
        'Prompt Quality, Safety and Reliability: Handling Missing Information',
        'Prompt Quality, Safety and Reliability: Grounding Responses in Provided Sources',
        'Prompt Quality, Safety and Reliability: Retrieval-Augmented Generation Basics',
        'Prompt Quality, Safety and Reliability: Tool-Using AI Assistants',
        'Prompt Quality, Safety and Reliability: Prompts for Multi-Step Workflows',
        'Prompt Quality, Safety and Reliability: System and User Instructions',
        'Prompt Quality, Safety and Reliability: Prompt Injection Awareness',
        'Prompt Libraries and Projects: Privacy and Sensitive Information',
        'Prompt Libraries and Projects: Reducing Hallucinations',
        'Prompt Libraries and Projects: Fact-Checking AI Responses',
        'Prompt Libraries and Projects: Bias and Fairness in Prompting',
        'Prompt Libraries and Projects: Prompt Reusability and Documentation',
        'Prompt Libraries and Projects: Building a Prompt Library',
        'Prompt Libraries and Projects: Designing a Prompt-Based Workflow',
        'Prompt Libraries and Projects: Final Prompt Engineering Project',
    ]),

    "Content Creation": ("🎬", [
        'Content Creation Foundations and Strategy: Introduction to Content Creation',
        'Content Creation Foundations and Strategy: Understanding Content Types',
        'Content Creation Foundations and Strategy: Identifying Your Target Audience',
        'Content Creation Foundations and Strategy: Choosing a Content Niche',
        'Content Creation Foundations and Strategy: Setting Content Goals',
        'Content Creation Foundations and Strategy: Building a Content Strategy',
        'Content Creation Foundations and Strategy: Researching Topics and Trends',
        'Content Creation Foundations and Strategy: Finding Reliable Sources',
        'Content Creation Foundations and Strategy: Brainstorming Content Ideas',
        'Content Creation Foundations and Strategy: Creating Audience Personas',
        'Research, Storytelling and Writing: Developing a Unique Content Voice',
        'Research, Storytelling and Writing: Storytelling Fundamentals',
        'Research, Storytelling and Writing: Writing Strong Headlines',
        'Research, Storytelling and Writing: Writing Engaging Introductions',
        'Research, Storytelling and Writing: Structuring Articles and Posts',
        'Research, Storytelling and Writing: Writing Clear and Concise Content',
        'Research, Storytelling and Writing: Editing and Proofreading',
        'Research, Storytelling and Writing: Grammar and Readability',
        'Research, Storytelling and Writing: Writing Blog Posts',
        'Research, Storytelling and Writing: Writing Social Media Captions',
        'Video, Audio and Visual Production: Creating Educational Content',
        'Video, Audio and Visual Production: Writing Scripts for Short Videos',
        'Video, Audio and Visual Production: Planning Long-Form Videos',
        'Video, Audio and Visual Production: Storyboarding Video Content',
        'Video, Audio and Visual Production: Basic Video Production',
        'Video, Audio and Visual Production: Recording Clear Audio',
        'Video, Audio and Visual Production: Video Editing Fundamentals',
        'Video, Audio and Visual Production: Creating Thumbnails',
        'Video, Audio and Visual Production: Image Selection and Editing',
        'AI-Assisted and Ethical Content: Graphic Design for Content',
        'AI-Assisted and Ethical Content: Color and Typography for Posts',
        'AI-Assisted and Ethical Content: Creating Carousels and Infographics',
        'AI-Assisted and Ethical Content: Designing Presentation Content',
        'AI-Assisted and Ethical Content: Content Creation with AI Tools',
        'AI-Assisted and Ethical Content: Writing Effective AI Prompts',
        'AI-Assisted and Ethical Content: Fact-Checking AI-Generated Content',
        'AI-Assisted and Ethical Content: Originality and Plagiarism Awareness',
        'AI-Assisted and Ethical Content: Copyright and Creative Commons',
        'SEO, Publishing and Analytics: Ethical Use of Images and Music',
        'SEO, Publishing and Analytics: Search Engine Optimization Basics',
        'SEO, Publishing and Analytics: Keyword Research Fundamentals',
        'SEO, Publishing and Analytics: Writing SEO-Friendly Content',
        'SEO, Publishing and Analytics: Accessible Content Design',
        'SEO, Publishing and Analytics: Content Calendars and Scheduling',
        'SEO, Publishing and Analytics: Repurposing Content Across Platforms',
        'SEO, Publishing and Analytics: Understanding Social Media Analytics',
        'SEO, Publishing and Analytics: Measuring Engagement',
        'Brand Building and Content Projects: Improving Content with Feedback',
        'Brand Building and Content Projects: Building a Personal Brand',
        'Brand Building and Content Projects: Portfolio and Content Showcase',
        'Brand Building and Content Projects: Content Collaboration Workflows',
        'Brand Building and Content Projects: Managing Content Projects',
        'Brand Building and Content Projects: Monetization Fundamentals',
        'Brand Building and Content Projects: Content Safety and Digital Wellbeing',
        'Brand Building and Content Projects: Building a Consistent Publishing Habit',
        'Brand Building and Content Projects: Final Content Creation Project',
    ]),


}

explanations = {
'Python Programming': 'Python is a readable, general-purpose language used for automation, websites, data analysis and AI.',
'Java Programming': 'Java is a statically typed language used for backend software, large applications and Android development. Java code is compiled to bytecode that runs on the Java Virtual Machine.',
'C Programming': 'C is a compiled language used in systems programming, embedded devices and performance-sensitive software. Because it exposes memory details, careful pointer and bounds handling is important.',
'C++ Programming': 'C++ supports procedural, object-oriented and generic programming. Its standard library provides containers and algorithms, while modern C++ features help manage resources safely.',
'PHP Programming': 'PHP is a server-side language commonly used to create dynamic websites. The server runs PHP and returns a response to the browser.',
'SQL': 'SQL is used to define, query and modify data in relational databases. Tables contain rows and columns; keys connect records and constraints protect data quality.',
'JavaScript': 'JavaScript adds behaviour to web pages and can also run on servers. It can react to events, update the DOM and communicate with APIs.',
'Web Development': 'Web development combines page structure, styling, browser behaviour, server routes, databases, security and deployment into a working website.',
'Web Designing': 'Web design organises visual elements so a page feels consistent, readable and easy to use across different screen sizes.',
'App Development': 'App development builds software for phones and tablets. Good apps consider touch input, screen sizes, lifecycle, network failures, privacy and performance.',
'UI/UX Design': 'UI is the visible interface; UX is the whole experience of completing a goal. Useful design is both understandable and accessible.',
'Artificial Intelligence': 'Artificial intelligence builds systems that perform tasks involving abilities such as perception, language, reasoning and decision-making.',
'Machine Learning': 'Machine learning trains models to find patterns in data. A useful workflow includes clean data, a fair split, a suitable metric and testing on unseen examples.',
'Computer Science': 'Computer science studies computation, algorithms, data, programming languages and the systems that run software. It asks not only how to code, but why a solution works.',
'Data Structures': 'A data structure organises information for particular operations. The best choice depends on how often the program searches, inserts, deletes or traverses data.',
'Cyber Security': 'Cybersecurity protects systems, accounts and data. Good practice combines least privilege, secure coding, updates, monitoring and authorised testing.',
'Prompt Making': 'A prompt is an instruction and context given to an AI model. Specific goals, audience, constraints and output format usually make a prompt more useful.',
'Content Creation': 'Good content starts with an audience and a purpose, uses accurate information, explains ideas clearly and gives the reader a useful next step.'}

examples = {
'Python Programming': ('name = "Maya"\nfor number in range(1, 4):\n    print(name, number)', 'Maya 1\nMaya 2\nMaya 3'),
'Java Programming': ('for (int i = 1; i <= 3; i++) {\n    System.out.println(i);\n}', '1\n2\n3'),
'C Programming': ('for (int i = 1; i <= 3; i++) {\n    printf("%d\\n", i);\n}', '1\n2\n3'),
'C++ Programming': ('std::vector<int> values = {3, 1, 2};\nstd::sort(values.begin(), values.end());', 'The vector becomes 1, 2, 3.'),
'PHP Programming': ('$topics = ["Python", "AI", "SQL"];\nforeach ($topics as $topic) { echo $topic . PHP_EOL; }', 'Python\nAI\nSQL'),
'SQL': ('SELECT name, mark\nFROM students\nWHERE mark >= 50\nORDER BY mark DESC;', 'Returns students who passed, with higher marks first.'),
'JavaScript': ('const double = number => number * 2;\nconsole.log(double(6));', '12'),
'Web Development': ('<main>\n  <h1>AI Tora</h1>\n  <p>Learn, practise and grow.</p>\n</main>', 'A page with a main heading and introductory text.'),
'Web Designing': (':root { --brand: #6d4aff; --radius: 16px; }\n.card { border-radius: var(--radius); }', 'Cards can share a consistent corner style using one design token.'),
'App Development': ('Dashboard -> Course -> Lesson -> Practice -> Result', 'A clear navigation path helps learners know what to do next.'),
'UI/UX Design': ('Task: “Find the Python lesson and tell me how to practise it.”', 'Watching a user complete the task can reveal unclear labels or navigation.'),
'Artificial Intelligence': ('A maze solver represents each open cell as a state and each possible move as an action.', 'A search algorithm explores possible routes to find a solution.'),
'Machine Learning': ('Workflow: load data -> inspect -> split -> train -> evaluate -> review mistakes.', 'A repeatable workflow makes experiments easier to compare.'),
'Computer Science': ('Binary 1011 = 1×8 + 0×4 + 1×2 + 1×1 = decimal 11.', 'Place values are powers of two, counted from the right.'),
'Data Structures': ('Stack: push A, push B, pop -> B.\nQueue: enqueue A, enqueue B, dequeue -> A.', 'A stack is last-in-first-out; a queue is first-in-first-out.'),
'Cyber Security': ('cursor.execute("SELECT * FROM students WHERE name = ?", (user_name,))', 'A parameterised query keeps user input separate from SQL syntax.'),
'Prompt Making': ('Explain Python loops to a beginner using an analogy, one code example, its output and one practice question.', 'A specific audience and requested format make the result easier to use.'),
'Content Creation': ('Structure: main idea -> explanation -> practical example -> common mistake -> recap.', 'A predictable structure helps readers follow a new topic.')}

exercises = {
'Python Programming': 'Write a function that accepts a list of marks and returns the highest mark.',
'Java Programming': 'Create a method that accepts two integers and returns their sum.',
'C Programming': 'Write a function that returns the larger of two integers.',
'C++ Programming': 'Add one more number to the vector before sorting it.',
'PHP Programming': 'Add a new topic to the array and display every item.',
'SQL': 'Write a query to find students with marks below 50.',
'JavaScript': 'Change the example so it triples a number instead of doubling it.',
'Web Development': 'Create a simple page with a heading, a paragraph and a link to a lesson.',
'Web Designing': 'Choose three CSS variables for brand colour, text colour and card radius.',
'App Development': 'Draw the navigation flow for editing a profile and saving the changes.',
'UI/UX Design': 'Write two tasks you could ask a classmate to complete during usability testing.',
'Artificial Intelligence': 'Choose one AI application and describe one benefit and one possible risk.',
'Machine Learning': 'Name two checks you would run before training a model.',
'Computer Science': 'Convert binary 1101 into decimal using place values.',
'Data Structures': 'Choose a data structure for keeping usernames unique and explain why.',
'Cyber Security': 'Explain why an API key should not be committed to a public repository.',
'Prompt Making': 'Improve a vague prompt so the answer includes an example and a short recap.',
'Content Creation': 'Write a clear title for a beginner lesson about SQL joins.'}


# ============================================================
# AI TORA — ADDITIONAL COURSES (30)
# Each new course has a 100-lesson curriculum outline.
# ============================================================
curricula.update({
    'Deep Learning': ('🧠', [
        'Neural Network Foundations: Core Concepts and Vocabulary',
        'Neural Network Foundations: How It Works Step by Step',
        'Neural Network Foundations: Tools, Setup and Workflow',
        'Neural Network Foundations: Worked Example',
        'Neural Network Foundations: Guided Hands-On Practice',
        'Neural Network Foundations: Common Mistakes and Debugging',
        'Neural Network Foundations: Design Choices and Trade-offs',
        'Neural Network Foundations: Testing and Quality Checks',
        'Neural Network Foundations: Real-World Use Case',
        'Neural Network Foundations: Module Challenge and Review',
        'Tensor Operations and Data Flow: Core Concepts and Vocabulary',
        'Tensor Operations and Data Flow: How It Works Step by Step',
        'Tensor Operations and Data Flow: Tools, Setup and Workflow',
        'Tensor Operations and Data Flow: Worked Example',
        'Tensor Operations and Data Flow: Guided Hands-On Practice',
        'Tensor Operations and Data Flow: Common Mistakes and Debugging',
        'Tensor Operations and Data Flow: Design Choices and Trade-offs',
        'Tensor Operations and Data Flow: Testing and Quality Checks',
        'Tensor Operations and Data Flow: Real-World Use Case',
        'Tensor Operations and Data Flow: Module Challenge and Review',
        'Activation and Loss Design: Core Concepts and Vocabulary',
        'Activation and Loss Design: How It Works Step by Step',
        'Activation and Loss Design: Tools, Setup and Workflow',
        'Activation and Loss Design: Worked Example',
        'Activation and Loss Design: Guided Hands-On Practice',
        'Activation and Loss Design: Common Mistakes and Debugging',
        'Activation and Loss Design: Design Choices and Trade-offs',
        'Activation and Loss Design: Testing and Quality Checks',
        'Activation and Loss Design: Real-World Use Case',
        'Activation and Loss Design: Module Challenge and Review',
        'Optimisation and Backpropagation: Core Concepts and Vocabulary',
        'Optimisation and Backpropagation: How It Works Step by Step',
        'Optimisation and Backpropagation: Tools, Setup and Workflow',
        'Optimisation and Backpropagation: Worked Example',
        'Optimisation and Backpropagation: Guided Hands-On Practice',
        'Optimisation and Backpropagation: Common Mistakes and Debugging',
        'Optimisation and Backpropagation: Design Choices and Trade-offs',
        'Optimisation and Backpropagation: Testing and Quality Checks',
        'Optimisation and Backpropagation: Real-World Use Case',
        'Optimisation and Backpropagation: Module Challenge and Review',
        'Training Data and Generalisation: Core Concepts and Vocabulary',
        'Training Data and Generalisation: How It Works Step by Step',
        'Training Data and Generalisation: Tools, Setup and Workflow',
        'Training Data and Generalisation: Worked Example',
        'Training Data and Generalisation: Guided Hands-On Practice',
        'Training Data and Generalisation: Common Mistakes and Debugging',
        'Training Data and Generalisation: Design Choices and Trade-offs',
        'Training Data and Generalisation: Testing and Quality Checks',
        'Training Data and Generalisation: Real-World Use Case',
        'Training Data and Generalisation: Module Challenge and Review',
        'Convolutional and Sequence Models: Core Concepts and Vocabulary',
        'Convolutional and Sequence Models: How It Works Step by Step',
        'Convolutional and Sequence Models: Tools, Setup and Workflow',
        'Convolutional and Sequence Models: Worked Example',
        'Convolutional and Sequence Models: Guided Hands-On Practice',
        'Convolutional and Sequence Models: Common Mistakes and Debugging',
        'Convolutional and Sequence Models: Design Choices and Trade-offs',
        'Convolutional and Sequence Models: Testing and Quality Checks',
        'Convolutional and Sequence Models: Real-World Use Case',
        'Convolutional and Sequence Models: Module Challenge and Review',
        'Transfer Learning and Fine-Tuning: Core Concepts and Vocabulary',
        'Transfer Learning and Fine-Tuning: How It Works Step by Step',
        'Transfer Learning and Fine-Tuning: Tools, Setup and Workflow',
        'Transfer Learning and Fine-Tuning: Worked Example',
        'Transfer Learning and Fine-Tuning: Guided Hands-On Practice',
        'Transfer Learning and Fine-Tuning: Common Mistakes and Debugging',
        'Transfer Learning and Fine-Tuning: Design Choices and Trade-offs',
        'Transfer Learning and Fine-Tuning: Testing and Quality Checks',
        'Transfer Learning and Fine-Tuning: Real-World Use Case',
        'Transfer Learning and Fine-Tuning: Module Challenge and Review',
        'Experiment Tracking and Evaluation: Core Concepts and Vocabulary',
        'Experiment Tracking and Evaluation: How It Works Step by Step',
        'Experiment Tracking and Evaluation: Tools, Setup and Workflow',
        'Experiment Tracking and Evaluation: Worked Example',
        'Experiment Tracking and Evaluation: Guided Hands-On Practice',
        'Experiment Tracking and Evaluation: Common Mistakes and Debugging',
        'Experiment Tracking and Evaluation: Design Choices and Trade-offs',
        'Experiment Tracking and Evaluation: Testing and Quality Checks',
        'Experiment Tracking and Evaluation: Real-World Use Case',
        'Experiment Tracking and Evaluation: Module Challenge and Review',
        'Deployment and Model Monitoring: Core Concepts and Vocabulary',
        'Deployment and Model Monitoring: How It Works Step by Step',
        'Deployment and Model Monitoring: Tools, Setup and Workflow',
        'Deployment and Model Monitoring: Worked Example',
        'Deployment and Model Monitoring: Guided Hands-On Practice',
        'Deployment and Model Monitoring: Common Mistakes and Debugging',
        'Deployment and Model Monitoring: Design Choices and Trade-offs',
        'Deployment and Model Monitoring: Testing and Quality Checks',
        'Deployment and Model Monitoring: Real-World Use Case',
        'Deployment and Model Monitoring: Module Challenge and Review',
        'Deep Learning Capstone: Core Concepts and Vocabulary',
        'Deep Learning Capstone: How It Works Step by Step',
        'Deep Learning Capstone: Tools, Setup and Workflow',
        'Deep Learning Capstone: Worked Example',
        'Deep Learning Capstone: Guided Hands-On Practice',
        'Deep Learning Capstone: Common Mistakes and Debugging',
        'Deep Learning Capstone: Design Choices and Trade-offs',
        'Deep Learning Capstone: Testing and Quality Checks',
        'Deep Learning Capstone: Real-World Use Case',
        'Deep Learning Capstone: Module Challenge and Review',
    ]),
    'Generative AI': ('✨', [
        'Generative AI Foundations: Core Concepts and Vocabulary',
        'Generative AI Foundations: How It Works Step by Step',
        'Generative AI Foundations: Tools, Setup and Workflow',
        'Generative AI Foundations: Worked Example',
        'Generative AI Foundations: Guided Hands-On Practice',
        'Generative AI Foundations: Common Mistakes and Debugging',
        'Generative AI Foundations: Design Choices and Trade-offs',
        'Generative AI Foundations: Testing and Quality Checks',
        'Generative AI Foundations: Real-World Use Case',
        'Generative AI Foundations: Module Challenge and Review',
        'Generative Model Families: Core Concepts and Vocabulary',
        'Generative Model Families: How It Works Step by Step',
        'Generative Model Families: Tools, Setup and Workflow',
        'Generative Model Families: Worked Example',
        'Generative Model Families: Guided Hands-On Practice',
        'Generative Model Families: Common Mistakes and Debugging',
        'Generative Model Families: Design Choices and Trade-offs',
        'Generative Model Families: Testing and Quality Checks',
        'Generative Model Families: Real-World Use Case',
        'Generative Model Families: Module Challenge and Review',
        'Prompt Design and Control: Core Concepts and Vocabulary',
        'Prompt Design and Control: How It Works Step by Step',
        'Prompt Design and Control: Tools, Setup and Workflow',
        'Prompt Design and Control: Worked Example',
        'Prompt Design and Control: Guided Hands-On Practice',
        'Prompt Design and Control: Common Mistakes and Debugging',
        'Prompt Design and Control: Design Choices and Trade-offs',
        'Prompt Design and Control: Testing and Quality Checks',
        'Prompt Design and Control: Real-World Use Case',
        'Prompt Design and Control: Module Challenge and Review',
        'Text Generation Workflows: Core Concepts and Vocabulary',
        'Text Generation Workflows: How It Works Step by Step',
        'Text Generation Workflows: Tools, Setup and Workflow',
        'Text Generation Workflows: Worked Example',
        'Text Generation Workflows: Guided Hands-On Practice',
        'Text Generation Workflows: Common Mistakes and Debugging',
        'Text Generation Workflows: Design Choices and Trade-offs',
        'Text Generation Workflows: Testing and Quality Checks',
        'Text Generation Workflows: Real-World Use Case',
        'Text Generation Workflows: Module Challenge and Review',
        'Image and Multimodal Generation: Core Concepts and Vocabulary',
        'Image and Multimodal Generation: How It Works Step by Step',
        'Image and Multimodal Generation: Tools, Setup and Workflow',
        'Image and Multimodal Generation: Worked Example',
        'Image and Multimodal Generation: Guided Hands-On Practice',
        'Image and Multimodal Generation: Common Mistakes and Debugging',
        'Image and Multimodal Generation: Design Choices and Trade-offs',
        'Image and Multimodal Generation: Testing and Quality Checks',
        'Image and Multimodal Generation: Real-World Use Case',
        'Image and Multimodal Generation: Module Challenge and Review',
        'Structured Output and Tool Use: Core Concepts and Vocabulary',
        'Structured Output and Tool Use: How It Works Step by Step',
        'Structured Output and Tool Use: Tools, Setup and Workflow',
        'Structured Output and Tool Use: Worked Example',
        'Structured Output and Tool Use: Guided Hands-On Practice',
        'Structured Output and Tool Use: Common Mistakes and Debugging',
        'Structured Output and Tool Use: Design Choices and Trade-offs',
        'Structured Output and Tool Use: Testing and Quality Checks',
        'Structured Output and Tool Use: Real-World Use Case',
        'Structured Output and Tool Use: Module Challenge and Review',
        'Grounding and Retrieval: Core Concepts and Vocabulary',
        'Grounding and Retrieval: How It Works Step by Step',
        'Grounding and Retrieval: Tools, Setup and Workflow',
        'Grounding and Retrieval: Worked Example',
        'Grounding and Retrieval: Guided Hands-On Practice',
        'Grounding and Retrieval: Common Mistakes and Debugging',
        'Grounding and Retrieval: Design Choices and Trade-offs',
        'Grounding and Retrieval: Testing and Quality Checks',
        'Grounding and Retrieval: Real-World Use Case',
        'Grounding and Retrieval: Module Challenge and Review',
        'Evaluation and Quality Assurance: Core Concepts and Vocabulary',
        'Evaluation and Quality Assurance: How It Works Step by Step',
        'Evaluation and Quality Assurance: Tools, Setup and Workflow',
        'Evaluation and Quality Assurance: Worked Example',
        'Evaluation and Quality Assurance: Guided Hands-On Practice',
        'Evaluation and Quality Assurance: Common Mistakes and Debugging',
        'Evaluation and Quality Assurance: Design Choices and Trade-offs',
        'Evaluation and Quality Assurance: Testing and Quality Checks',
        'Evaluation and Quality Assurance: Real-World Use Case',
        'Evaluation and Quality Assurance: Module Challenge and Review',
        'Safety, Privacy and Copyright: Core Concepts and Vocabulary',
        'Safety, Privacy and Copyright: How It Works Step by Step',
        'Safety, Privacy and Copyright: Tools, Setup and Workflow',
        'Safety, Privacy and Copyright: Worked Example',
        'Safety, Privacy and Copyright: Guided Hands-On Practice',
        'Safety, Privacy and Copyright: Common Mistakes and Debugging',
        'Safety, Privacy and Copyright: Design Choices and Trade-offs',
        'Safety, Privacy and Copyright: Testing and Quality Checks',
        'Safety, Privacy and Copyright: Real-World Use Case',
        'Safety, Privacy and Copyright: Module Challenge and Review',
        'Generative AI Application Project: Core Concepts and Vocabulary',
        'Generative AI Application Project: How It Works Step by Step',
        'Generative AI Application Project: Tools, Setup and Workflow',
        'Generative AI Application Project: Worked Example',
        'Generative AI Application Project: Guided Hands-On Practice',
        'Generative AI Application Project: Common Mistakes and Debugging',
        'Generative AI Application Project: Design Choices and Trade-offs',
        'Generative AI Application Project: Testing and Quality Checks',
        'Generative AI Application Project: Real-World Use Case',
        'Generative AI Application Project: Module Challenge and Review',
    ]),
    'Large Language Models': ('💬', [
        'LLM Foundations: Core Concepts and Vocabulary',
        'LLM Foundations: How It Works Step by Step',
        'LLM Foundations: Tools, Setup and Workflow',
        'LLM Foundations: Worked Example',
        'LLM Foundations: Guided Hands-On Practice',
        'LLM Foundations: Common Mistakes and Debugging',
        'LLM Foundations: Design Choices and Trade-offs',
        'LLM Foundations: Testing and Quality Checks',
        'LLM Foundations: Real-World Use Case',
        'LLM Foundations: Module Challenge and Review',
        'Tokens and Context Management: Core Concepts and Vocabulary',
        'Tokens and Context Management: How It Works Step by Step',
        'Tokens and Context Management: Tools, Setup and Workflow',
        'Tokens and Context Management: Worked Example',
        'Tokens and Context Management: Guided Hands-On Practice',
        'Tokens and Context Management: Common Mistakes and Debugging',
        'Tokens and Context Management: Design Choices and Trade-offs',
        'Tokens and Context Management: Testing and Quality Checks',
        'Tokens and Context Management: Real-World Use Case',
        'Tokens and Context Management: Module Challenge and Review',
        'Transformer Architecture: Core Concepts and Vocabulary',
        'Transformer Architecture: How It Works Step by Step',
        'Transformer Architecture: Tools, Setup and Workflow',
        'Transformer Architecture: Worked Example',
        'Transformer Architecture: Guided Hands-On Practice',
        'Transformer Architecture: Common Mistakes and Debugging',
        'Transformer Architecture: Design Choices and Trade-offs',
        'Transformer Architecture: Testing and Quality Checks',
        'Transformer Architecture: Real-World Use Case',
        'Transformer Architecture: Module Challenge and Review',
        'Embeddings and Semantic Search: Core Concepts and Vocabulary',
        'Embeddings and Semantic Search: How It Works Step by Step',
        'Embeddings and Semantic Search: Tools, Setup and Workflow',
        'Embeddings and Semantic Search: Worked Example',
        'Embeddings and Semantic Search: Guided Hands-On Practice',
        'Embeddings and Semantic Search: Common Mistakes and Debugging',
        'Embeddings and Semantic Search: Design Choices and Trade-offs',
        'Embeddings and Semantic Search: Testing and Quality Checks',
        'Embeddings and Semantic Search: Real-World Use Case',
        'Embeddings and Semantic Search: Module Challenge and Review',
        'Prompting and Instruction Design: Core Concepts and Vocabulary',
        'Prompting and Instruction Design: How It Works Step by Step',
        'Prompting and Instruction Design: Tools, Setup and Workflow',
        'Prompting and Instruction Design: Worked Example',
        'Prompting and Instruction Design: Guided Hands-On Practice',
        'Prompting and Instruction Design: Common Mistakes and Debugging',
        'Prompting and Instruction Design: Design Choices and Trade-offs',
        'Prompting and Instruction Design: Testing and Quality Checks',
        'Prompting and Instruction Design: Real-World Use Case',
        'Prompting and Instruction Design: Module Challenge and Review',
        'Inference Parameters and Output Control: Core Concepts and Vocabulary',
        'Inference Parameters and Output Control: How It Works Step by Step',
        'Inference Parameters and Output Control: Tools, Setup and Workflow',
        'Inference Parameters and Output Control: Worked Example',
        'Inference Parameters and Output Control: Guided Hands-On Practice',
        'Inference Parameters and Output Control: Common Mistakes and Debugging',
        'Inference Parameters and Output Control: Design Choices and Trade-offs',
        'Inference Parameters and Output Control: Testing and Quality Checks',
        'Inference Parameters and Output Control: Real-World Use Case',
        'Inference Parameters and Output Control: Module Challenge and Review',
        'Retrieval-Augmented Generation: Core Concepts and Vocabulary',
        'Retrieval-Augmented Generation: How It Works Step by Step',
        'Retrieval-Augmented Generation: Tools, Setup and Workflow',
        'Retrieval-Augmented Generation: Worked Example',
        'Retrieval-Augmented Generation: Guided Hands-On Practice',
        'Retrieval-Augmented Generation: Common Mistakes and Debugging',
        'Retrieval-Augmented Generation: Design Choices and Trade-offs',
        'Retrieval-Augmented Generation: Testing and Quality Checks',
        'Retrieval-Augmented Generation: Real-World Use Case',
        'Retrieval-Augmented Generation: Module Challenge and Review',
        'Fine-Tuning and Adaptation: Core Concepts and Vocabulary',
        'Fine-Tuning and Adaptation: How It Works Step by Step',
        'Fine-Tuning and Adaptation: Tools, Setup and Workflow',
        'Fine-Tuning and Adaptation: Worked Example',
        'Fine-Tuning and Adaptation: Guided Hands-On Practice',
        'Fine-Tuning and Adaptation: Common Mistakes and Debugging',
        'Fine-Tuning and Adaptation: Design Choices and Trade-offs',
        'Fine-Tuning and Adaptation: Testing and Quality Checks',
        'Fine-Tuning and Adaptation: Real-World Use Case',
        'Fine-Tuning and Adaptation: Module Challenge and Review',
        'Evaluation, Safety and Reliability: Core Concepts and Vocabulary',
        'Evaluation, Safety and Reliability: How It Works Step by Step',
        'Evaluation, Safety and Reliability: Tools, Setup and Workflow',
        'Evaluation, Safety and Reliability: Worked Example',
        'Evaluation, Safety and Reliability: Guided Hands-On Practice',
        'Evaluation, Safety and Reliability: Common Mistakes and Debugging',
        'Evaluation, Safety and Reliability: Design Choices and Trade-offs',
        'Evaluation, Safety and Reliability: Testing and Quality Checks',
        'Evaluation, Safety and Reliability: Real-World Use Case',
        'Evaluation, Safety and Reliability: Module Challenge and Review',
        'LLM Application Capstone: Core Concepts and Vocabulary',
        'LLM Application Capstone: How It Works Step by Step',
        'LLM Application Capstone: Tools, Setup and Workflow',
        'LLM Application Capstone: Worked Example',
        'LLM Application Capstone: Guided Hands-On Practice',
        'LLM Application Capstone: Common Mistakes and Debugging',
        'LLM Application Capstone: Design Choices and Trade-offs',
        'LLM Application Capstone: Testing and Quality Checks',
        'LLM Application Capstone: Real-World Use Case',
        'LLM Application Capstone: Module Challenge and Review',
    ]),
    'AI Agents and Automation': ('🦾', [
        'Agent Foundations: Core Concepts and Vocabulary',
        'Agent Foundations: How It Works Step by Step',
        'Agent Foundations: Tools, Setup and Workflow',
        'Agent Foundations: Worked Example',
        'Agent Foundations: Guided Hands-On Practice',
        'Agent Foundations: Common Mistakes and Debugging',
        'Agent Foundations: Design Choices and Trade-offs',
        'Agent Foundations: Testing and Quality Checks',
        'Agent Foundations: Real-World Use Case',
        'Agent Foundations: Module Challenge and Review',
        'Task Decomposition and Planning: Core Concepts and Vocabulary',
        'Task Decomposition and Planning: How It Works Step by Step',
        'Task Decomposition and Planning: Tools, Setup and Workflow',
        'Task Decomposition and Planning: Worked Example',
        'Task Decomposition and Planning: Guided Hands-On Practice',
        'Task Decomposition and Planning: Common Mistakes and Debugging',
        'Task Decomposition and Planning: Design Choices and Trade-offs',
        'Task Decomposition and Planning: Testing and Quality Checks',
        'Task Decomposition and Planning: Real-World Use Case',
        'Task Decomposition and Planning: Module Challenge and Review',
        'Tools and Function Calling: Core Concepts and Vocabulary',
        'Tools and Function Calling: How It Works Step by Step',
        'Tools and Function Calling: Tools, Setup and Workflow',
        'Tools and Function Calling: Worked Example',
        'Tools and Function Calling: Guided Hands-On Practice',
        'Tools and Function Calling: Common Mistakes and Debugging',
        'Tools and Function Calling: Design Choices and Trade-offs',
        'Tools and Function Calling: Testing and Quality Checks',
        'Tools and Function Calling: Real-World Use Case',
        'Tools and Function Calling: Module Challenge and Review',
        'State, Memory and Context: Core Concepts and Vocabulary',
        'State, Memory and Context: How It Works Step by Step',
        'State, Memory and Context: Tools, Setup and Workflow',
        'State, Memory and Context: Worked Example',
        'State, Memory and Context: Guided Hands-On Practice',
        'State, Memory and Context: Common Mistakes and Debugging',
        'State, Memory and Context: Design Choices and Trade-offs',
        'State, Memory and Context: Testing and Quality Checks',
        'State, Memory and Context: Real-World Use Case',
        'State, Memory and Context: Module Challenge and Review',
        'Workflow Orchestration: Core Concepts and Vocabulary',
        'Workflow Orchestration: How It Works Step by Step',
        'Workflow Orchestration: Tools, Setup and Workflow',
        'Workflow Orchestration: Worked Example',
        'Workflow Orchestration: Guided Hands-On Practice',
        'Workflow Orchestration: Common Mistakes and Debugging',
        'Workflow Orchestration: Design Choices and Trade-offs',
        'Workflow Orchestration: Testing and Quality Checks',
        'Workflow Orchestration: Real-World Use Case',
        'Workflow Orchestration: Module Challenge and Review',
        'Approvals and Guardrails: Core Concepts and Vocabulary',
        'Approvals and Guardrails: How It Works Step by Step',
        'Approvals and Guardrails: Tools, Setup and Workflow',
        'Approvals and Guardrails: Worked Example',
        'Approvals and Guardrails: Guided Hands-On Practice',
        'Approvals and Guardrails: Common Mistakes and Debugging',
        'Approvals and Guardrails: Design Choices and Trade-offs',
        'Approvals and Guardrails: Testing and Quality Checks',
        'Approvals and Guardrails: Real-World Use Case',
        'Approvals and Guardrails: Module Challenge and Review',
        'Retries and Failure Recovery: Core Concepts and Vocabulary',
        'Retries and Failure Recovery: How It Works Step by Step',
        'Retries and Failure Recovery: Tools, Setup and Workflow',
        'Retries and Failure Recovery: Worked Example',
        'Retries and Failure Recovery: Guided Hands-On Practice',
        'Retries and Failure Recovery: Common Mistakes and Debugging',
        'Retries and Failure Recovery: Design Choices and Trade-offs',
        'Retries and Failure Recovery: Testing and Quality Checks',
        'Retries and Failure Recovery: Real-World Use Case',
        'Retries and Failure Recovery: Module Challenge and Review',
        'Agent Evaluation and Observability: Core Concepts and Vocabulary',
        'Agent Evaluation and Observability: How It Works Step by Step',
        'Agent Evaluation and Observability: Tools, Setup and Workflow',
        'Agent Evaluation and Observability: Worked Example',
        'Agent Evaluation and Observability: Guided Hands-On Practice',
        'Agent Evaluation and Observability: Common Mistakes and Debugging',
        'Agent Evaluation and Observability: Design Choices and Trade-offs',
        'Agent Evaluation and Observability: Testing and Quality Checks',
        'Agent Evaluation and Observability: Real-World Use Case',
        'Agent Evaluation and Observability: Module Challenge and Review',
        'Integrations and Automation: Core Concepts and Vocabulary',
        'Integrations and Automation: How It Works Step by Step',
        'Integrations and Automation: Tools, Setup and Workflow',
        'Integrations and Automation: Worked Example',
        'Integrations and Automation: Guided Hands-On Practice',
        'Integrations and Automation: Common Mistakes and Debugging',
        'Integrations and Automation: Design Choices and Trade-offs',
        'Integrations and Automation: Testing and Quality Checks',
        'Integrations and Automation: Real-World Use Case',
        'Integrations and Automation: Module Challenge and Review',
        'AI Agent Capstone: Core Concepts and Vocabulary',
        'AI Agent Capstone: How It Works Step by Step',
        'AI Agent Capstone: Tools, Setup and Workflow',
        'AI Agent Capstone: Worked Example',
        'AI Agent Capstone: Guided Hands-On Practice',
        'AI Agent Capstone: Common Mistakes and Debugging',
        'AI Agent Capstone: Design Choices and Trade-offs',
        'AI Agent Capstone: Testing and Quality Checks',
        'AI Agent Capstone: Real-World Use Case',
        'AI Agent Capstone: Module Challenge and Review',
    ]),
    'Natural Language Processing': ('🗣️', [
        'NLP Foundations: Core Concepts and Vocabulary',
        'NLP Foundations: How It Works Step by Step',
        'NLP Foundations: Tools, Setup and Workflow',
        'NLP Foundations: Worked Example',
        'NLP Foundations: Guided Hands-On Practice',
        'NLP Foundations: Common Mistakes and Debugging',
        'NLP Foundations: Design Choices and Trade-offs',
        'NLP Foundations: Testing and Quality Checks',
        'NLP Foundations: Real-World Use Case',
        'NLP Foundations: Module Challenge and Review',
        'Text Collection and Cleaning: Core Concepts and Vocabulary',
        'Text Collection and Cleaning: How It Works Step by Step',
        'Text Collection and Cleaning: Tools, Setup and Workflow',
        'Text Collection and Cleaning: Worked Example',
        'Text Collection and Cleaning: Guided Hands-On Practice',
        'Text Collection and Cleaning: Common Mistakes and Debugging',
        'Text Collection and Cleaning: Design Choices and Trade-offs',
        'Text Collection and Cleaning: Testing and Quality Checks',
        'Text Collection and Cleaning: Real-World Use Case',
        'Text Collection and Cleaning: Module Challenge and Review',
        'Tokenisation and Linguistic Features: Core Concepts and Vocabulary',
        'Tokenisation and Linguistic Features: How It Works Step by Step',
        'Tokenisation and Linguistic Features: Tools, Setup and Workflow',
        'Tokenisation and Linguistic Features: Worked Example',
        'Tokenisation and Linguistic Features: Guided Hands-On Practice',
        'Tokenisation and Linguistic Features: Common Mistakes and Debugging',
        'Tokenisation and Linguistic Features: Design Choices and Trade-offs',
        'Tokenisation and Linguistic Features: Testing and Quality Checks',
        'Tokenisation and Linguistic Features: Real-World Use Case',
        'Tokenisation and Linguistic Features: Module Challenge and Review',
        'Classical Text Representations: Core Concepts and Vocabulary',
        'Classical Text Representations: How It Works Step by Step',
        'Classical Text Representations: Tools, Setup and Workflow',
        'Classical Text Representations: Worked Example',
        'Classical Text Representations: Guided Hands-On Practice',
        'Classical Text Representations: Common Mistakes and Debugging',
        'Classical Text Representations: Design Choices and Trade-offs',
        'Classical Text Representations: Testing and Quality Checks',
        'Classical Text Representations: Real-World Use Case',
        'Classical Text Representations: Module Challenge and Review',
        'Text Classification: Core Concepts and Vocabulary',
        'Text Classification: How It Works Step by Step',
        'Text Classification: Tools, Setup and Workflow',
        'Text Classification: Worked Example',
        'Text Classification: Guided Hands-On Practice',
        'Text Classification: Common Mistakes and Debugging',
        'Text Classification: Design Choices and Trade-offs',
        'Text Classification: Testing and Quality Checks',
        'Text Classification: Real-World Use Case',
        'Text Classification: Module Challenge and Review',
        'Information Extraction: Core Concepts and Vocabulary',
        'Information Extraction: How It Works Step by Step',
        'Information Extraction: Tools, Setup and Workflow',
        'Information Extraction: Worked Example',
        'Information Extraction: Guided Hands-On Practice',
        'Information Extraction: Common Mistakes and Debugging',
        'Information Extraction: Design Choices and Trade-offs',
        'Information Extraction: Testing and Quality Checks',
        'Information Extraction: Real-World Use Case',
        'Information Extraction: Module Challenge and Review',
        'Language Models and Transformers: Core Concepts and Vocabulary',
        'Language Models and Transformers: How It Works Step by Step',
        'Language Models and Transformers: Tools, Setup and Workflow',
        'Language Models and Transformers: Worked Example',
        'Language Models and Transformers: Guided Hands-On Practice',
        'Language Models and Transformers: Common Mistakes and Debugging',
        'Language Models and Transformers: Design Choices and Trade-offs',
        'Language Models and Transformers: Testing and Quality Checks',
        'Language Models and Transformers: Real-World Use Case',
        'Language Models and Transformers: Module Challenge and Review',
        'Evaluation and Error Analysis: Core Concepts and Vocabulary',
        'Evaluation and Error Analysis: How It Works Step by Step',
        'Evaluation and Error Analysis: Tools, Setup and Workflow',
        'Evaluation and Error Analysis: Worked Example',
        'Evaluation and Error Analysis: Guided Hands-On Practice',
        'Evaluation and Error Analysis: Common Mistakes and Debugging',
        'Evaluation and Error Analysis: Design Choices and Trade-offs',
        'Evaluation and Error Analysis: Testing and Quality Checks',
        'Evaluation and Error Analysis: Real-World Use Case',
        'Evaluation and Error Analysis: Module Challenge and Review',
        'Multilingual NLP and Responsible Use: Core Concepts and Vocabulary',
        'Multilingual NLP and Responsible Use: How It Works Step by Step',
        'Multilingual NLP and Responsible Use: Tools, Setup and Workflow',
        'Multilingual NLP and Responsible Use: Worked Example',
        'Multilingual NLP and Responsible Use: Guided Hands-On Practice',
        'Multilingual NLP and Responsible Use: Common Mistakes and Debugging',
        'Multilingual NLP and Responsible Use: Design Choices and Trade-offs',
        'Multilingual NLP and Responsible Use: Testing and Quality Checks',
        'Multilingual NLP and Responsible Use: Real-World Use Case',
        'Multilingual NLP and Responsible Use: Module Challenge and Review',
        'NLP Application Capstone: Core Concepts and Vocabulary',
        'NLP Application Capstone: How It Works Step by Step',
        'NLP Application Capstone: Tools, Setup and Workflow',
        'NLP Application Capstone: Worked Example',
        'NLP Application Capstone: Guided Hands-On Practice',
        'NLP Application Capstone: Common Mistakes and Debugging',
        'NLP Application Capstone: Design Choices and Trade-offs',
        'NLP Application Capstone: Testing and Quality Checks',
        'NLP Application Capstone: Real-World Use Case',
        'NLP Application Capstone: Module Challenge and Review',
    ]),
    'Computer Vision': ('👁️', [
        'Computer Vision Foundations: Core Concepts and Vocabulary',
        'Computer Vision Foundations: How It Works Step by Step',
        'Computer Vision Foundations: Tools, Setup and Workflow',
        'Computer Vision Foundations: Worked Example',
        'Computer Vision Foundations: Guided Hands-On Practice',
        'Computer Vision Foundations: Common Mistakes and Debugging',
        'Computer Vision Foundations: Design Choices and Trade-offs',
        'Computer Vision Foundations: Testing and Quality Checks',
        'Computer Vision Foundations: Real-World Use Case',
        'Computer Vision Foundations: Module Challenge and Review',
        'Image Data and Preprocessing: Core Concepts and Vocabulary',
        'Image Data and Preprocessing: How It Works Step by Step',
        'Image Data and Preprocessing: Tools, Setup and Workflow',
        'Image Data and Preprocessing: Worked Example',
        'Image Data and Preprocessing: Guided Hands-On Practice',
        'Image Data and Preprocessing: Common Mistakes and Debugging',
        'Image Data and Preprocessing: Design Choices and Trade-offs',
        'Image Data and Preprocessing: Testing and Quality Checks',
        'Image Data and Preprocessing: Real-World Use Case',
        'Image Data and Preprocessing: Module Challenge and Review',
        'Image Geometry and Transformations: Core Concepts and Vocabulary',
        'Image Geometry and Transformations: How It Works Step by Step',
        'Image Geometry and Transformations: Tools, Setup and Workflow',
        'Image Geometry and Transformations: Worked Example',
        'Image Geometry and Transformations: Guided Hands-On Practice',
        'Image Geometry and Transformations: Common Mistakes and Debugging',
        'Image Geometry and Transformations: Design Choices and Trade-offs',
        'Image Geometry and Transformations: Testing and Quality Checks',
        'Image Geometry and Transformations: Real-World Use Case',
        'Image Geometry and Transformations: Module Challenge and Review',
        'Filtering and Feature Extraction: Core Concepts and Vocabulary',
        'Filtering and Feature Extraction: How It Works Step by Step',
        'Filtering and Feature Extraction: Tools, Setup and Workflow',
        'Filtering and Feature Extraction: Worked Example',
        'Filtering and Feature Extraction: Guided Hands-On Practice',
        'Filtering and Feature Extraction: Common Mistakes and Debugging',
        'Filtering and Feature Extraction: Design Choices and Trade-offs',
        'Filtering and Feature Extraction: Testing and Quality Checks',
        'Filtering and Feature Extraction: Real-World Use Case',
        'Filtering and Feature Extraction: Module Challenge and Review',
        'Convolutional Neural Networks: Core Concepts and Vocabulary',
        'Convolutional Neural Networks: How It Works Step by Step',
        'Convolutional Neural Networks: Tools, Setup and Workflow',
        'Convolutional Neural Networks: Worked Example',
        'Convolutional Neural Networks: Guided Hands-On Practice',
        'Convolutional Neural Networks: Common Mistakes and Debugging',
        'Convolutional Neural Networks: Design Choices and Trade-offs',
        'Convolutional Neural Networks: Testing and Quality Checks',
        'Convolutional Neural Networks: Real-World Use Case',
        'Convolutional Neural Networks: Module Challenge and Review',
        'Image Classification: Core Concepts and Vocabulary',
        'Image Classification: How It Works Step by Step',
        'Image Classification: Tools, Setup and Workflow',
        'Image Classification: Worked Example',
        'Image Classification: Guided Hands-On Practice',
        'Image Classification: Common Mistakes and Debugging',
        'Image Classification: Design Choices and Trade-offs',
        'Image Classification: Testing and Quality Checks',
        'Image Classification: Real-World Use Case',
        'Image Classification: Module Challenge and Review',
        'Object Detection and Segmentation: Core Concepts and Vocabulary',
        'Object Detection and Segmentation: How It Works Step by Step',
        'Object Detection and Segmentation: Tools, Setup and Workflow',
        'Object Detection and Segmentation: Worked Example',
        'Object Detection and Segmentation: Guided Hands-On Practice',
        'Object Detection and Segmentation: Common Mistakes and Debugging',
        'Object Detection and Segmentation: Design Choices and Trade-offs',
        'Object Detection and Segmentation: Testing and Quality Checks',
        'Object Detection and Segmentation: Real-World Use Case',
        'Object Detection and Segmentation: Module Challenge and Review',
        'Transfer Learning and Augmentation: Core Concepts and Vocabulary',
        'Transfer Learning and Augmentation: How It Works Step by Step',
        'Transfer Learning and Augmentation: Tools, Setup and Workflow',
        'Transfer Learning and Augmentation: Worked Example',
        'Transfer Learning and Augmentation: Guided Hands-On Practice',
        'Transfer Learning and Augmentation: Common Mistakes and Debugging',
        'Transfer Learning and Augmentation: Design Choices and Trade-offs',
        'Transfer Learning and Augmentation: Testing and Quality Checks',
        'Transfer Learning and Augmentation: Real-World Use Case',
        'Transfer Learning and Augmentation: Module Challenge and Review',
        'Evaluation, Bias and Deployment: Core Concepts and Vocabulary',
        'Evaluation, Bias and Deployment: How It Works Step by Step',
        'Evaluation, Bias and Deployment: Tools, Setup and Workflow',
        'Evaluation, Bias and Deployment: Worked Example',
        'Evaluation, Bias and Deployment: Guided Hands-On Practice',
        'Evaluation, Bias and Deployment: Common Mistakes and Debugging',
        'Evaluation, Bias and Deployment: Design Choices and Trade-offs',
        'Evaluation, Bias and Deployment: Testing and Quality Checks',
        'Evaluation, Bias and Deployment: Real-World Use Case',
        'Evaluation, Bias and Deployment: Module Challenge and Review',
        'Computer Vision Capstone: Core Concepts and Vocabulary',
        'Computer Vision Capstone: How It Works Step by Step',
        'Computer Vision Capstone: Tools, Setup and Workflow',
        'Computer Vision Capstone: Worked Example',
        'Computer Vision Capstone: Guided Hands-On Practice',
        'Computer Vision Capstone: Common Mistakes and Debugging',
        'Computer Vision Capstone: Design Choices and Trade-offs',
        'Computer Vision Capstone: Testing and Quality Checks',
        'Computer Vision Capstone: Real-World Use Case',
        'Computer Vision Capstone: Module Challenge and Review',
    ]),
    'Data Science with Python': ('📊', [
        'Data Science Workflow: Core Concepts and Vocabulary',
        'Data Science Workflow: How It Works Step by Step',
        'Data Science Workflow: Tools, Setup and Workflow',
        'Data Science Workflow: Worked Example',
        'Data Science Workflow: Guided Hands-On Practice',
        'Data Science Workflow: Common Mistakes and Debugging',
        'Data Science Workflow: Design Choices and Trade-offs',
        'Data Science Workflow: Testing and Quality Checks',
        'Data Science Workflow: Real-World Use Case',
        'Data Science Workflow: Module Challenge and Review',
        'Python Data Tooling: Core Concepts and Vocabulary',
        'Python Data Tooling: How It Works Step by Step',
        'Python Data Tooling: Tools, Setup and Workflow',
        'Python Data Tooling: Worked Example',
        'Python Data Tooling: Guided Hands-On Practice',
        'Python Data Tooling: Common Mistakes and Debugging',
        'Python Data Tooling: Design Choices and Trade-offs',
        'Python Data Tooling: Testing and Quality Checks',
        'Python Data Tooling: Real-World Use Case',
        'Python Data Tooling: Module Challenge and Review',
        'Data Import and Data Types: Core Concepts and Vocabulary',
        'Data Import and Data Types: How It Works Step by Step',
        'Data Import and Data Types: Tools, Setup and Workflow',
        'Data Import and Data Types: Worked Example',
        'Data Import and Data Types: Guided Hands-On Practice',
        'Data Import and Data Types: Common Mistakes and Debugging',
        'Data Import and Data Types: Design Choices and Trade-offs',
        'Data Import and Data Types: Testing and Quality Checks',
        'Data Import and Data Types: Real-World Use Case',
        'Data Import and Data Types: Module Challenge and Review',
        'Data Cleaning and Quality: Core Concepts and Vocabulary',
        'Data Cleaning and Quality: How It Works Step by Step',
        'Data Cleaning and Quality: Tools, Setup and Workflow',
        'Data Cleaning and Quality: Worked Example',
        'Data Cleaning and Quality: Guided Hands-On Practice',
        'Data Cleaning and Quality: Common Mistakes and Debugging',
        'Data Cleaning and Quality: Design Choices and Trade-offs',
        'Data Cleaning and Quality: Testing and Quality Checks',
        'Data Cleaning and Quality: Real-World Use Case',
        'Data Cleaning and Quality: Module Challenge and Review',
        'Exploratory Data Analysis: Core Concepts and Vocabulary',
        'Exploratory Data Analysis: How It Works Step by Step',
        'Exploratory Data Analysis: Tools, Setup and Workflow',
        'Exploratory Data Analysis: Worked Example',
        'Exploratory Data Analysis: Guided Hands-On Practice',
        'Exploratory Data Analysis: Common Mistakes and Debugging',
        'Exploratory Data Analysis: Design Choices and Trade-offs',
        'Exploratory Data Analysis: Testing and Quality Checks',
        'Exploratory Data Analysis: Real-World Use Case',
        'Exploratory Data Analysis: Module Challenge and Review',
        'Statistics and Sampling: Core Concepts and Vocabulary',
        'Statistics and Sampling: How It Works Step by Step',
        'Statistics and Sampling: Tools, Setup and Workflow',
        'Statistics and Sampling: Worked Example',
        'Statistics and Sampling: Guided Hands-On Practice',
        'Statistics and Sampling: Common Mistakes and Debugging',
        'Statistics and Sampling: Design Choices and Trade-offs',
        'Statistics and Sampling: Testing and Quality Checks',
        'Statistics and Sampling: Real-World Use Case',
        'Statistics and Sampling: Module Challenge and Review',
        'Visualisation and Storytelling: Core Concepts and Vocabulary',
        'Visualisation and Storytelling: How It Works Step by Step',
        'Visualisation and Storytelling: Tools, Setup and Workflow',
        'Visualisation and Storytelling: Worked Example',
        'Visualisation and Storytelling: Guided Hands-On Practice',
        'Visualisation and Storytelling: Common Mistakes and Debugging',
        'Visualisation and Storytelling: Design Choices and Trade-offs',
        'Visualisation and Storytelling: Testing and Quality Checks',
        'Visualisation and Storytelling: Real-World Use Case',
        'Visualisation and Storytelling: Module Challenge and Review',
        'Feature Engineering and Modelling: Core Concepts and Vocabulary',
        'Feature Engineering and Modelling: How It Works Step by Step',
        'Feature Engineering and Modelling: Tools, Setup and Workflow',
        'Feature Engineering and Modelling: Worked Example',
        'Feature Engineering and Modelling: Guided Hands-On Practice',
        'Feature Engineering and Modelling: Common Mistakes and Debugging',
        'Feature Engineering and Modelling: Design Choices and Trade-offs',
        'Feature Engineering and Modelling: Testing and Quality Checks',
        'Feature Engineering and Modelling: Real-World Use Case',
        'Feature Engineering and Modelling: Module Challenge and Review',
        'Communicating and Reproducing Results: Core Concepts and Vocabulary',
        'Communicating and Reproducing Results: How It Works Step by Step',
        'Communicating and Reproducing Results: Tools, Setup and Workflow',
        'Communicating and Reproducing Results: Worked Example',
        'Communicating and Reproducing Results: Guided Hands-On Practice',
        'Communicating and Reproducing Results: Common Mistakes and Debugging',
        'Communicating and Reproducing Results: Design Choices and Trade-offs',
        'Communicating and Reproducing Results: Testing and Quality Checks',
        'Communicating and Reproducing Results: Real-World Use Case',
        'Communicating and Reproducing Results: Module Challenge and Review',
        'Data Science Capstone: Core Concepts and Vocabulary',
        'Data Science Capstone: How It Works Step by Step',
        'Data Science Capstone: Tools, Setup and Workflow',
        'Data Science Capstone: Worked Example',
        'Data Science Capstone: Guided Hands-On Practice',
        'Data Science Capstone: Common Mistakes and Debugging',
        'Data Science Capstone: Design Choices and Trade-offs',
        'Data Science Capstone: Testing and Quality Checks',
        'Data Science Capstone: Real-World Use Case',
        'Data Science Capstone: Module Challenge and Review',
    ]),
    'Mathematics for AI': ('➗', [
        'Mathematical Notation and Functions: Core Concepts and Vocabulary',
        'Mathematical Notation and Functions: How It Works Step by Step',
        'Mathematical Notation and Functions: Tools, Setup and Workflow',
        'Mathematical Notation and Functions: Worked Example',
        'Mathematical Notation and Functions: Guided Hands-On Practice',
        'Mathematical Notation and Functions: Common Mistakes and Debugging',
        'Mathematical Notation and Functions: Design Choices and Trade-offs',
        'Mathematical Notation and Functions: Testing and Quality Checks',
        'Mathematical Notation and Functions: Real-World Use Case',
        'Mathematical Notation and Functions: Module Challenge and Review',
        'Vectors and Geometry: Core Concepts and Vocabulary',
        'Vectors and Geometry: How It Works Step by Step',
        'Vectors and Geometry: Tools, Setup and Workflow',
        'Vectors and Geometry: Worked Example',
        'Vectors and Geometry: Guided Hands-On Practice',
        'Vectors and Geometry: Common Mistakes and Debugging',
        'Vectors and Geometry: Design Choices and Trade-offs',
        'Vectors and Geometry: Testing and Quality Checks',
        'Vectors and Geometry: Real-World Use Case',
        'Vectors and Geometry: Module Challenge and Review',
        'Matrices and Linear Transformations: Core Concepts and Vocabulary',
        'Matrices and Linear Transformations: How It Works Step by Step',
        'Matrices and Linear Transformations: Tools, Setup and Workflow',
        'Matrices and Linear Transformations: Worked Example',
        'Matrices and Linear Transformations: Guided Hands-On Practice',
        'Matrices and Linear Transformations: Common Mistakes and Debugging',
        'Matrices and Linear Transformations: Design Choices and Trade-offs',
        'Matrices and Linear Transformations: Testing and Quality Checks',
        'Matrices and Linear Transformations: Real-World Use Case',
        'Matrices and Linear Transformations: Module Challenge and Review',
        'Linear Algebra Applications: Core Concepts and Vocabulary',
        'Linear Algebra Applications: How It Works Step by Step',
        'Linear Algebra Applications: Tools, Setup and Workflow',
        'Linear Algebra Applications: Worked Example',
        'Linear Algebra Applications: Guided Hands-On Practice',
        'Linear Algebra Applications: Common Mistakes and Debugging',
        'Linear Algebra Applications: Design Choices and Trade-offs',
        'Linear Algebra Applications: Testing and Quality Checks',
        'Linear Algebra Applications: Real-World Use Case',
        'Linear Algebra Applications: Module Challenge and Review',
        'Probability Foundations: Core Concepts and Vocabulary',
        'Probability Foundations: How It Works Step by Step',
        'Probability Foundations: Tools, Setup and Workflow',
        'Probability Foundations: Worked Example',
        'Probability Foundations: Guided Hands-On Practice',
        'Probability Foundations: Common Mistakes and Debugging',
        'Probability Foundations: Design Choices and Trade-offs',
        'Probability Foundations: Testing and Quality Checks',
        'Probability Foundations: Real-World Use Case',
        'Probability Foundations: Module Challenge and Review',
        'Random Variables and Distributions: Core Concepts and Vocabulary',
        'Random Variables and Distributions: How It Works Step by Step',
        'Random Variables and Distributions: Tools, Setup and Workflow',
        'Random Variables and Distributions: Worked Example',
        'Random Variables and Distributions: Guided Hands-On Practice',
        'Random Variables and Distributions: Common Mistakes and Debugging',
        'Random Variables and Distributions: Design Choices and Trade-offs',
        'Random Variables and Distributions: Testing and Quality Checks',
        'Random Variables and Distributions: Real-World Use Case',
        'Random Variables and Distributions: Module Challenge and Review',
        'Statistics and Estimation: Core Concepts and Vocabulary',
        'Statistics and Estimation: How It Works Step by Step',
        'Statistics and Estimation: Tools, Setup and Workflow',
        'Statistics and Estimation: Worked Example',
        'Statistics and Estimation: Guided Hands-On Practice',
        'Statistics and Estimation: Common Mistakes and Debugging',
        'Statistics and Estimation: Design Choices and Trade-offs',
        'Statistics and Estimation: Testing and Quality Checks',
        'Statistics and Estimation: Real-World Use Case',
        'Statistics and Estimation: Module Challenge and Review',
        'Derivatives and Gradients: Core Concepts and Vocabulary',
        'Derivatives and Gradients: How It Works Step by Step',
        'Derivatives and Gradients: Tools, Setup and Workflow',
        'Derivatives and Gradients: Worked Example',
        'Derivatives and Gradients: Guided Hands-On Practice',
        'Derivatives and Gradients: Common Mistakes and Debugging',
        'Derivatives and Gradients: Design Choices and Trade-offs',
        'Derivatives and Gradients: Testing and Quality Checks',
        'Derivatives and Gradients: Real-World Use Case',
        'Derivatives and Gradients: Module Challenge and Review',
        'Optimisation for Learning: Core Concepts and Vocabulary',
        'Optimisation for Learning: How It Works Step by Step',
        'Optimisation for Learning: Tools, Setup and Workflow',
        'Optimisation for Learning: Worked Example',
        'Optimisation for Learning: Guided Hands-On Practice',
        'Optimisation for Learning: Common Mistakes and Debugging',
        'Optimisation for Learning: Design Choices and Trade-offs',
        'Optimisation for Learning: Testing and Quality Checks',
        'Optimisation for Learning: Real-World Use Case',
        'Optimisation for Learning: Module Challenge and Review',
        'Mathematics for AI Capstone: Core Concepts and Vocabulary',
        'Mathematics for AI Capstone: How It Works Step by Step',
        'Mathematics for AI Capstone: Tools, Setup and Workflow',
        'Mathematics for AI Capstone: Worked Example',
        'Mathematics for AI Capstone: Guided Hands-On Practice',
        'Mathematics for AI Capstone: Common Mistakes and Debugging',
        'Mathematics for AI Capstone: Design Choices and Trade-offs',
        'Mathematics for AI Capstone: Testing and Quality Checks',
        'Mathematics for AI Capstone: Real-World Use Case',
        'Mathematics for AI Capstone: Module Challenge and Review',
    ]),
    'Advanced Python': ('🐍', [
        'Python Internals and Object Model: Core Concepts and Vocabulary',
        'Python Internals and Object Model: How It Works Step by Step',
        'Python Internals and Object Model: Tools, Setup and Workflow',
        'Python Internals and Object Model: Worked Example',
        'Python Internals and Object Model: Guided Hands-On Practice',
        'Python Internals and Object Model: Common Mistakes and Debugging',
        'Python Internals and Object Model: Design Choices and Trade-offs',
        'Python Internals and Object Model: Testing and Quality Checks',
        'Python Internals and Object Model: Real-World Use Case',
        'Python Internals and Object Model: Module Challenge and Review',
        'Iterators and Generators: Core Concepts and Vocabulary',
        'Iterators and Generators: How It Works Step by Step',
        'Iterators and Generators: Tools, Setup and Workflow',
        'Iterators and Generators: Worked Example',
        'Iterators and Generators: Guided Hands-On Practice',
        'Iterators and Generators: Common Mistakes and Debugging',
        'Iterators and Generators: Design Choices and Trade-offs',
        'Iterators and Generators: Testing and Quality Checks',
        'Iterators and Generators: Real-World Use Case',
        'Iterators and Generators: Module Challenge and Review',
        'Functions and Decorators: Core Concepts and Vocabulary',
        'Functions and Decorators: How It Works Step by Step',
        'Functions and Decorators: Tools, Setup and Workflow',
        'Functions and Decorators: Worked Example',
        'Functions and Decorators: Guided Hands-On Practice',
        'Functions and Decorators: Common Mistakes and Debugging',
        'Functions and Decorators: Design Choices and Trade-offs',
        'Functions and Decorators: Testing and Quality Checks',
        'Functions and Decorators: Real-World Use Case',
        'Functions and Decorators: Module Challenge and Review',
        'Classes and Data Models: Core Concepts and Vocabulary',
        'Classes and Data Models: How It Works Step by Step',
        'Classes and Data Models: Tools, Setup and Workflow',
        'Classes and Data Models: Worked Example',
        'Classes and Data Models: Guided Hands-On Practice',
        'Classes and Data Models: Common Mistakes and Debugging',
        'Classes and Data Models: Design Choices and Trade-offs',
        'Classes and Data Models: Testing and Quality Checks',
        'Classes and Data Models: Real-World Use Case',
        'Classes and Data Models: Module Challenge and Review',
        'Typing and API Design: Core Concepts and Vocabulary',
        'Typing and API Design: How It Works Step by Step',
        'Typing and API Design: Tools, Setup and Workflow',
        'Typing and API Design: Worked Example',
        'Typing and API Design: Guided Hands-On Practice',
        'Typing and API Design: Common Mistakes and Debugging',
        'Typing and API Design: Design Choices and Trade-offs',
        'Typing and API Design: Testing and Quality Checks',
        'Typing and API Design: Real-World Use Case',
        'Typing and API Design: Module Challenge and Review',
        'Files, Context Managers and Resources: Core Concepts and Vocabulary',
        'Files, Context Managers and Resources: How It Works Step by Step',
        'Files, Context Managers and Resources: Tools, Setup and Workflow',
        'Files, Context Managers and Resources: Worked Example',
        'Files, Context Managers and Resources: Guided Hands-On Practice',
        'Files, Context Managers and Resources: Common Mistakes and Debugging',
        'Files, Context Managers and Resources: Design Choices and Trade-offs',
        'Files, Context Managers and Resources: Testing and Quality Checks',
        'Files, Context Managers and Resources: Real-World Use Case',
        'Files, Context Managers and Resources: Module Challenge and Review',
        'Concurrency and Asynchronous Code: Core Concepts and Vocabulary',
        'Concurrency and Asynchronous Code: How It Works Step by Step',
        'Concurrency and Asynchronous Code: Tools, Setup and Workflow',
        'Concurrency and Asynchronous Code: Worked Example',
        'Concurrency and Asynchronous Code: Guided Hands-On Practice',
        'Concurrency and Asynchronous Code: Common Mistakes and Debugging',
        'Concurrency and Asynchronous Code: Design Choices and Trade-offs',
        'Concurrency and Asynchronous Code: Testing and Quality Checks',
        'Concurrency and Asynchronous Code: Real-World Use Case',
        'Concurrency and Asynchronous Code: Module Challenge and Review',
        'Testing and Debugging: Core Concepts and Vocabulary',
        'Testing and Debugging: How It Works Step by Step',
        'Testing and Debugging: Tools, Setup and Workflow',
        'Testing and Debugging: Worked Example',
        'Testing and Debugging: Guided Hands-On Practice',
        'Testing and Debugging: Common Mistakes and Debugging',
        'Testing and Debugging: Design Choices and Trade-offs',
        'Testing and Debugging: Testing and Quality Checks',
        'Testing and Debugging: Real-World Use Case',
        'Testing and Debugging: Module Challenge and Review',
        'Packaging and Performance: Core Concepts and Vocabulary',
        'Packaging and Performance: How It Works Step by Step',
        'Packaging and Performance: Tools, Setup and Workflow',
        'Packaging and Performance: Worked Example',
        'Packaging and Performance: Guided Hands-On Practice',
        'Packaging and Performance: Common Mistakes and Debugging',
        'Packaging and Performance: Design Choices and Trade-offs',
        'Packaging and Performance: Testing and Quality Checks',
        'Packaging and Performance: Real-World Use Case',
        'Packaging and Performance: Module Challenge and Review',
        'Advanced Python Capstone: Core Concepts and Vocabulary',
        'Advanced Python Capstone: How It Works Step by Step',
        'Advanced Python Capstone: Tools, Setup and Workflow',
        'Advanced Python Capstone: Worked Example',
        'Advanced Python Capstone: Guided Hands-On Practice',
        'Advanced Python Capstone: Common Mistakes and Debugging',
        'Advanced Python Capstone: Design Choices and Trade-offs',
        'Advanced Python Capstone: Testing and Quality Checks',
        'Advanced Python Capstone: Real-World Use Case',
        'Advanced Python Capstone: Module Challenge and Review',
    ]),
    'React.js': ('⚛️', [
        'React and Component Architecture: Core Concepts and Vocabulary',
        'React and Component Architecture: How It Works Step by Step',
        'React and Component Architecture: Tools, Setup and Workflow',
        'React and Component Architecture: Worked Example',
        'React and Component Architecture: Guided Hands-On Practice',
        'React and Component Architecture: Common Mistakes and Debugging',
        'React and Component Architecture: Design Choices and Trade-offs',
        'React and Component Architecture: Testing and Quality Checks',
        'React and Component Architecture: Real-World Use Case',
        'React and Component Architecture: Module Challenge and Review',
        'JSX and Rendering: Core Concepts and Vocabulary',
        'JSX and Rendering: How It Works Step by Step',
        'JSX and Rendering: Tools, Setup and Workflow',
        'JSX and Rendering: Worked Example',
        'JSX and Rendering: Guided Hands-On Practice',
        'JSX and Rendering: Common Mistakes and Debugging',
        'JSX and Rendering: Design Choices and Trade-offs',
        'JSX and Rendering: Testing and Quality Checks',
        'JSX and Rendering: Real-World Use Case',
        'JSX and Rendering: Module Challenge and Review',
        'Props and Component Composition: Core Concepts and Vocabulary',
        'Props and Component Composition: How It Works Step by Step',
        'Props and Component Composition: Tools, Setup and Workflow',
        'Props and Component Composition: Worked Example',
        'Props and Component Composition: Guided Hands-On Practice',
        'Props and Component Composition: Common Mistakes and Debugging',
        'Props and Component Composition: Design Choices and Trade-offs',
        'Props and Component Composition: Testing and Quality Checks',
        'Props and Component Composition: Real-World Use Case',
        'Props and Component Composition: Module Challenge and Review',
        'State and Event Handling: Core Concepts and Vocabulary',
        'State and Event Handling: How It Works Step by Step',
        'State and Event Handling: Tools, Setup and Workflow',
        'State and Event Handling: Worked Example',
        'State and Event Handling: Guided Hands-On Practice',
        'State and Event Handling: Common Mistakes and Debugging',
        'State and Event Handling: Design Choices and Trade-offs',
        'State and Event Handling: Testing and Quality Checks',
        'State and Event Handling: Real-World Use Case',
        'State and Event Handling: Module Challenge and Review',
        'Forms and Validation: Core Concepts and Vocabulary',
        'Forms and Validation: How It Works Step by Step',
        'Forms and Validation: Tools, Setup and Workflow',
        'Forms and Validation: Worked Example',
        'Forms and Validation: Guided Hands-On Practice',
        'Forms and Validation: Common Mistakes and Debugging',
        'Forms and Validation: Design Choices and Trade-offs',
        'Forms and Validation: Testing and Quality Checks',
        'Forms and Validation: Real-World Use Case',
        'Forms and Validation: Module Challenge and Review',
        'Effects and Data Fetching: Core Concepts and Vocabulary',
        'Effects and Data Fetching: How It Works Step by Step',
        'Effects and Data Fetching: Tools, Setup and Workflow',
        'Effects and Data Fetching: Worked Example',
        'Effects and Data Fetching: Guided Hands-On Practice',
        'Effects and Data Fetching: Common Mistakes and Debugging',
        'Effects and Data Fetching: Design Choices and Trade-offs',
        'Effects and Data Fetching: Testing and Quality Checks',
        'Effects and Data Fetching: Real-World Use Case',
        'Effects and Data Fetching: Module Challenge and Review',
        'Routing and Navigation: Core Concepts and Vocabulary',
        'Routing and Navigation: How It Works Step by Step',
        'Routing and Navigation: Tools, Setup and Workflow',
        'Routing and Navigation: Worked Example',
        'Routing and Navigation: Guided Hands-On Practice',
        'Routing and Navigation: Common Mistakes and Debugging',
        'Routing and Navigation: Design Choices and Trade-offs',
        'Routing and Navigation: Testing and Quality Checks',
        'Routing and Navigation: Real-World Use Case',
        'Routing and Navigation: Module Challenge and Review',
        'Reusable Hooks and Patterns: Core Concepts and Vocabulary',
        'Reusable Hooks and Patterns: How It Works Step by Step',
        'Reusable Hooks and Patterns: Tools, Setup and Workflow',
        'Reusable Hooks and Patterns: Worked Example',
        'Reusable Hooks and Patterns: Guided Hands-On Practice',
        'Reusable Hooks and Patterns: Common Mistakes and Debugging',
        'Reusable Hooks and Patterns: Design Choices and Trade-offs',
        'Reusable Hooks and Patterns: Testing and Quality Checks',
        'Reusable Hooks and Patterns: Real-World Use Case',
        'Reusable Hooks and Patterns: Module Challenge and Review',
        'Testing, Accessibility and Performance: Core Concepts and Vocabulary',
        'Testing, Accessibility and Performance: How It Works Step by Step',
        'Testing, Accessibility and Performance: Tools, Setup and Workflow',
        'Testing, Accessibility and Performance: Worked Example',
        'Testing, Accessibility and Performance: Guided Hands-On Practice',
        'Testing, Accessibility and Performance: Common Mistakes and Debugging',
        'Testing, Accessibility and Performance: Design Choices and Trade-offs',
        'Testing, Accessibility and Performance: Testing and Quality Checks',
        'Testing, Accessibility and Performance: Real-World Use Case',
        'Testing, Accessibility and Performance: Module Challenge and Review',
        'React Application Capstone: Core Concepts and Vocabulary',
        'React Application Capstone: How It Works Step by Step',
        'React Application Capstone: Tools, Setup and Workflow',
        'React Application Capstone: Worked Example',
        'React Application Capstone: Guided Hands-On Practice',
        'React Application Capstone: Common Mistakes and Debugging',
        'React Application Capstone: Design Choices and Trade-offs',
        'React Application Capstone: Testing and Quality Checks',
        'React Application Capstone: Real-World Use Case',
        'React Application Capstone: Module Challenge and Review',
    ]),
    'Node.js & Express.js': ('🟢', [
        'Node.js Runtime Foundations: Core Concepts and Vocabulary',
        'Node.js Runtime Foundations: How It Works Step by Step',
        'Node.js Runtime Foundations: Tools, Setup and Workflow',
        'Node.js Runtime Foundations: Worked Example',
        'Node.js Runtime Foundations: Guided Hands-On Practice',
        'Node.js Runtime Foundations: Common Mistakes and Debugging',
        'Node.js Runtime Foundations: Design Choices and Trade-offs',
        'Node.js Runtime Foundations: Testing and Quality Checks',
        'Node.js Runtime Foundations: Real-World Use Case',
        'Node.js Runtime Foundations: Module Challenge and Review',
        'Modules, npm and Project Setup: Core Concepts and Vocabulary',
        'Modules, npm and Project Setup: How It Works Step by Step',
        'Modules, npm and Project Setup: Tools, Setup and Workflow',
        'Modules, npm and Project Setup: Worked Example',
        'Modules, npm and Project Setup: Guided Hands-On Practice',
        'Modules, npm and Project Setup: Common Mistakes and Debugging',
        'Modules, npm and Project Setup: Design Choices and Trade-offs',
        'Modules, npm and Project Setup: Testing and Quality Checks',
        'Modules, npm and Project Setup: Real-World Use Case',
        'Modules, npm and Project Setup: Module Challenge and Review',
        'Asynchronous JavaScript: Core Concepts and Vocabulary',
        'Asynchronous JavaScript: How It Works Step by Step',
        'Asynchronous JavaScript: Tools, Setup and Workflow',
        'Asynchronous JavaScript: Worked Example',
        'Asynchronous JavaScript: Guided Hands-On Practice',
        'Asynchronous JavaScript: Common Mistakes and Debugging',
        'Asynchronous JavaScript: Design Choices and Trade-offs',
        'Asynchronous JavaScript: Testing and Quality Checks',
        'Asynchronous JavaScript: Real-World Use Case',
        'Asynchronous JavaScript: Module Challenge and Review',
        'Express Application Structure: Core Concepts and Vocabulary',
        'Express Application Structure: How It Works Step by Step',
        'Express Application Structure: Tools, Setup and Workflow',
        'Express Application Structure: Worked Example',
        'Express Application Structure: Guided Hands-On Practice',
        'Express Application Structure: Common Mistakes and Debugging',
        'Express Application Structure: Design Choices and Trade-offs',
        'Express Application Structure: Testing and Quality Checks',
        'Express Application Structure: Real-World Use Case',
        'Express Application Structure: Module Challenge and Review',
        'Routing and Middleware: Core Concepts and Vocabulary',
        'Routing and Middleware: How It Works Step by Step',
        'Routing and Middleware: Tools, Setup and Workflow',
        'Routing and Middleware: Worked Example',
        'Routing and Middleware: Guided Hands-On Practice',
        'Routing and Middleware: Common Mistakes and Debugging',
        'Routing and Middleware: Design Choices and Trade-offs',
        'Routing and Middleware: Testing and Quality Checks',
        'Routing and Middleware: Real-World Use Case',
        'Routing and Middleware: Module Challenge and Review',
        'Validation and Error Handling: Core Concepts and Vocabulary',
        'Validation and Error Handling: How It Works Step by Step',
        'Validation and Error Handling: Tools, Setup and Workflow',
        'Validation and Error Handling: Worked Example',
        'Validation and Error Handling: Guided Hands-On Practice',
        'Validation and Error Handling: Common Mistakes and Debugging',
        'Validation and Error Handling: Design Choices and Trade-offs',
        'Validation and Error Handling: Testing and Quality Checks',
        'Validation and Error Handling: Real-World Use Case',
        'Validation and Error Handling: Module Challenge and Review',
        'Authentication and Security: Core Concepts and Vocabulary',
        'Authentication and Security: How It Works Step by Step',
        'Authentication and Security: Tools, Setup and Workflow',
        'Authentication and Security: Worked Example',
        'Authentication and Security: Guided Hands-On Practice',
        'Authentication and Security: Common Mistakes and Debugging',
        'Authentication and Security: Design Choices and Trade-offs',
        'Authentication and Security: Testing and Quality Checks',
        'Authentication and Security: Real-World Use Case',
        'Authentication and Security: Module Challenge and Review',
        'Database Integration: Core Concepts and Vocabulary',
        'Database Integration: How It Works Step by Step',
        'Database Integration: Tools, Setup and Workflow',
        'Database Integration: Worked Example',
        'Database Integration: Guided Hands-On Practice',
        'Database Integration: Common Mistakes and Debugging',
        'Database Integration: Design Choices and Trade-offs',
        'Database Integration: Testing and Quality Checks',
        'Database Integration: Real-World Use Case',
        'Database Integration: Module Challenge and Review',
        'API Testing and Deployment: Core Concepts and Vocabulary',
        'API Testing and Deployment: How It Works Step by Step',
        'API Testing and Deployment: Tools, Setup and Workflow',
        'API Testing and Deployment: Worked Example',
        'API Testing and Deployment: Guided Hands-On Practice',
        'API Testing and Deployment: Common Mistakes and Debugging',
        'API Testing and Deployment: Design Choices and Trade-offs',
        'API Testing and Deployment: Testing and Quality Checks',
        'API Testing and Deployment: Real-World Use Case',
        'API Testing and Deployment: Module Challenge and Review',
        'Node.js Capstone: Core Concepts and Vocabulary',
        'Node.js Capstone: How It Works Step by Step',
        'Node.js Capstone: Tools, Setup and Workflow',
        'Node.js Capstone: Worked Example',
        'Node.js Capstone: Guided Hands-On Practice',
        'Node.js Capstone: Common Mistakes and Debugging',
        'Node.js Capstone: Design Choices and Trade-offs',
        'Node.js Capstone: Testing and Quality Checks',
        'Node.js Capstone: Real-World Use Case',
        'Node.js Capstone: Module Challenge and Review',
    ]),
    'Full-Stack Development': ('🧱', [
        'Full-Stack Architecture: Core Concepts and Vocabulary',
        'Full-Stack Architecture: How It Works Step by Step',
        'Full-Stack Architecture: Tools, Setup and Workflow',
        'Full-Stack Architecture: Worked Example',
        'Full-Stack Architecture: Guided Hands-On Practice',
        'Full-Stack Architecture: Common Mistakes and Debugging',
        'Full-Stack Architecture: Design Choices and Trade-offs',
        'Full-Stack Architecture: Testing and Quality Checks',
        'Full-Stack Architecture: Real-World Use Case',
        'Full-Stack Architecture: Module Challenge and Review',
        'Requirements and Project Planning: Core Concepts and Vocabulary',
        'Requirements and Project Planning: How It Works Step by Step',
        'Requirements and Project Planning: Tools, Setup and Workflow',
        'Requirements and Project Planning: Worked Example',
        'Requirements and Project Planning: Guided Hands-On Practice',
        'Requirements and Project Planning: Common Mistakes and Debugging',
        'Requirements and Project Planning: Design Choices and Trade-offs',
        'Requirements and Project Planning: Testing and Quality Checks',
        'Requirements and Project Planning: Real-World Use Case',
        'Requirements and Project Planning: Module Challenge and Review',
        'Frontend UI and State: Core Concepts and Vocabulary',
        'Frontend UI and State: How It Works Step by Step',
        'Frontend UI and State: Tools, Setup and Workflow',
        'Frontend UI and State: Worked Example',
        'Frontend UI and State: Guided Hands-On Practice',
        'Frontend UI and State: Common Mistakes and Debugging',
        'Frontend UI and State: Design Choices and Trade-offs',
        'Frontend UI and State: Testing and Quality Checks',
        'Frontend UI and State: Real-World Use Case',
        'Frontend UI and State: Module Challenge and Review',
        'Backend Design and Routes: Core Concepts and Vocabulary',
        'Backend Design and Routes: How It Works Step by Step',
        'Backend Design and Routes: Tools, Setup and Workflow',
        'Backend Design and Routes: Worked Example',
        'Backend Design and Routes: Guided Hands-On Practice',
        'Backend Design and Routes: Common Mistakes and Debugging',
        'Backend Design and Routes: Design Choices and Trade-offs',
        'Backend Design and Routes: Testing and Quality Checks',
        'Backend Design and Routes: Real-World Use Case',
        'Backend Design and Routes: Module Challenge and Review',
        'HTTP and API Contracts: Core Concepts and Vocabulary',
        'HTTP and API Contracts: How It Works Step by Step',
        'HTTP and API Contracts: Tools, Setup and Workflow',
        'HTTP and API Contracts: Worked Example',
        'HTTP and API Contracts: Guided Hands-On Practice',
        'HTTP and API Contracts: Common Mistakes and Debugging',
        'HTTP and API Contracts: Design Choices and Trade-offs',
        'HTTP and API Contracts: Testing and Quality Checks',
        'HTTP and API Contracts: Real-World Use Case',
        'HTTP and API Contracts: Module Challenge and Review',
        'Database Modelling: Core Concepts and Vocabulary',
        'Database Modelling: How It Works Step by Step',
        'Database Modelling: Tools, Setup and Workflow',
        'Database Modelling: Worked Example',
        'Database Modelling: Guided Hands-On Practice',
        'Database Modelling: Common Mistakes and Debugging',
        'Database Modelling: Design Choices and Trade-offs',
        'Database Modelling: Testing and Quality Checks',
        'Database Modelling: Real-World Use Case',
        'Database Modelling: Module Challenge and Review',
        'Authentication and Authorisation: Core Concepts and Vocabulary',
        'Authentication and Authorisation: How It Works Step by Step',
        'Authentication and Authorisation: Tools, Setup and Workflow',
        'Authentication and Authorisation: Worked Example',
        'Authentication and Authorisation: Guided Hands-On Practice',
        'Authentication and Authorisation: Common Mistakes and Debugging',
        'Authentication and Authorisation: Design Choices and Trade-offs',
        'Authentication and Authorisation: Testing and Quality Checks',
        'Authentication and Authorisation: Real-World Use Case',
        'Authentication and Authorisation: Module Challenge and Review',
        'Integration and Error States: Core Concepts and Vocabulary',
        'Integration and Error States: How It Works Step by Step',
        'Integration and Error States: Tools, Setup and Workflow',
        'Integration and Error States: Worked Example',
        'Integration and Error States: Guided Hands-On Practice',
        'Integration and Error States: Common Mistakes and Debugging',
        'Integration and Error States: Design Choices and Trade-offs',
        'Integration and Error States: Testing and Quality Checks',
        'Integration and Error States: Real-World Use Case',
        'Integration and Error States: Module Challenge and Review',
        'Testing, Security and Performance: Core Concepts and Vocabulary',
        'Testing, Security and Performance: How It Works Step by Step',
        'Testing, Security and Performance: Tools, Setup and Workflow',
        'Testing, Security and Performance: Worked Example',
        'Testing, Security and Performance: Guided Hands-On Practice',
        'Testing, Security and Performance: Common Mistakes and Debugging',
        'Testing, Security and Performance: Design Choices and Trade-offs',
        'Testing, Security and Performance: Testing and Quality Checks',
        'Testing, Security and Performance: Real-World Use Case',
        'Testing, Security and Performance: Module Challenge and Review',
        'Full-Stack Capstone: Core Concepts and Vocabulary',
        'Full-Stack Capstone: How It Works Step by Step',
        'Full-Stack Capstone: Tools, Setup and Workflow',
        'Full-Stack Capstone: Worked Example',
        'Full-Stack Capstone: Guided Hands-On Practice',
        'Full-Stack Capstone: Common Mistakes and Debugging',
        'Full-Stack Capstone: Design Choices and Trade-offs',
        'Full-Stack Capstone: Testing and Quality Checks',
        'Full-Stack Capstone: Real-World Use Case',
        'Full-Stack Capstone: Module Challenge and Review',
    ]),
    'Git & GitHub': ('🐙', [
        'Version Control Concepts: Core Concepts and Vocabulary',
        'Version Control Concepts: How It Works Step by Step',
        'Version Control Concepts: Tools, Setup and Workflow',
        'Version Control Concepts: Worked Example',
        'Version Control Concepts: Guided Hands-On Practice',
        'Version Control Concepts: Common Mistakes and Debugging',
        'Version Control Concepts: Design Choices and Trade-offs',
        'Version Control Concepts: Testing and Quality Checks',
        'Version Control Concepts: Real-World Use Case',
        'Version Control Concepts: Module Challenge and Review',
        'Repository Setup and Configuration: Core Concepts and Vocabulary',
        'Repository Setup and Configuration: How It Works Step by Step',
        'Repository Setup and Configuration: Tools, Setup and Workflow',
        'Repository Setup and Configuration: Worked Example',
        'Repository Setup and Configuration: Guided Hands-On Practice',
        'Repository Setup and Configuration: Common Mistakes and Debugging',
        'Repository Setup and Configuration: Design Choices and Trade-offs',
        'Repository Setup and Configuration: Testing and Quality Checks',
        'Repository Setup and Configuration: Real-World Use Case',
        'Repository Setup and Configuration: Module Challenge and Review',
        'Staging and Commit Craft: Core Concepts and Vocabulary',
        'Staging and Commit Craft: How It Works Step by Step',
        'Staging and Commit Craft: Tools, Setup and Workflow',
        'Staging and Commit Craft: Worked Example',
        'Staging and Commit Craft: Guided Hands-On Practice',
        'Staging and Commit Craft: Common Mistakes and Debugging',
        'Staging and Commit Craft: Design Choices and Trade-offs',
        'Staging and Commit Craft: Testing and Quality Checks',
        'Staging and Commit Craft: Real-World Use Case',
        'Staging and Commit Craft: Module Challenge and Review',
        'Branches and Parallel Work: Core Concepts and Vocabulary',
        'Branches and Parallel Work: How It Works Step by Step',
        'Branches and Parallel Work: Tools, Setup and Workflow',
        'Branches and Parallel Work: Worked Example',
        'Branches and Parallel Work: Guided Hands-On Practice',
        'Branches and Parallel Work: Common Mistakes and Debugging',
        'Branches and Parallel Work: Design Choices and Trade-offs',
        'Branches and Parallel Work: Testing and Quality Checks',
        'Branches and Parallel Work: Real-World Use Case',
        'Branches and Parallel Work: Module Challenge and Review',
        'Merging and Conflict Resolution: Core Concepts and Vocabulary',
        'Merging and Conflict Resolution: How It Works Step by Step',
        'Merging and Conflict Resolution: Tools, Setup and Workflow',
        'Merging and Conflict Resolution: Worked Example',
        'Merging and Conflict Resolution: Guided Hands-On Practice',
        'Merging and Conflict Resolution: Common Mistakes and Debugging',
        'Merging and Conflict Resolution: Design Choices and Trade-offs',
        'Merging and Conflict Resolution: Testing and Quality Checks',
        'Merging and Conflict Resolution: Real-World Use Case',
        'Merging and Conflict Resolution: Module Challenge and Review',
        'Remote Repositories: Core Concepts and Vocabulary',
        'Remote Repositories: How It Works Step by Step',
        'Remote Repositories: Tools, Setup and Workflow',
        'Remote Repositories: Worked Example',
        'Remote Repositories: Guided Hands-On Practice',
        'Remote Repositories: Common Mistakes and Debugging',
        'Remote Repositories: Design Choices and Trade-offs',
        'Remote Repositories: Testing and Quality Checks',
        'Remote Repositories: Real-World Use Case',
        'Remote Repositories: Module Challenge and Review',
        'Pull Requests and Collaboration: Core Concepts and Vocabulary',
        'Pull Requests and Collaboration: How It Works Step by Step',
        'Pull Requests and Collaboration: Tools, Setup and Workflow',
        'Pull Requests and Collaboration: Worked Example',
        'Pull Requests and Collaboration: Guided Hands-On Practice',
        'Pull Requests and Collaboration: Common Mistakes and Debugging',
        'Pull Requests and Collaboration: Design Choices and Trade-offs',
        'Pull Requests and Collaboration: Testing and Quality Checks',
        'Pull Requests and Collaboration: Real-World Use Case',
        'Pull Requests and Collaboration: Module Challenge and Review',
        'History, Tags and Releases: Core Concepts and Vocabulary',
        'History, Tags and Releases: How It Works Step by Step',
        'History, Tags and Releases: Tools, Setup and Workflow',
        'History, Tags and Releases: Worked Example',
        'History, Tags and Releases: Guided Hands-On Practice',
        'History, Tags and Releases: Common Mistakes and Debugging',
        'History, Tags and Releases: Design Choices and Trade-offs',
        'History, Tags and Releases: Testing and Quality Checks',
        'History, Tags and Releases: Real-World Use Case',
        'History, Tags and Releases: Module Challenge and Review',
        'Automation and Repository Hygiene: Core Concepts and Vocabulary',
        'Automation and Repository Hygiene: How It Works Step by Step',
        'Automation and Repository Hygiene: Tools, Setup and Workflow',
        'Automation and Repository Hygiene: Worked Example',
        'Automation and Repository Hygiene: Guided Hands-On Practice',
        'Automation and Repository Hygiene: Common Mistakes and Debugging',
        'Automation and Repository Hygiene: Design Choices and Trade-offs',
        'Automation and Repository Hygiene: Testing and Quality Checks',
        'Automation and Repository Hygiene: Real-World Use Case',
        'Automation and Repository Hygiene: Module Challenge and Review',
        'Portfolio Repository Capstone: Core Concepts and Vocabulary',
        'Portfolio Repository Capstone: How It Works Step by Step',
        'Portfolio Repository Capstone: Tools, Setup and Workflow',
        'Portfolio Repository Capstone: Worked Example',
        'Portfolio Repository Capstone: Guided Hands-On Practice',
        'Portfolio Repository Capstone: Common Mistakes and Debugging',
        'Portfolio Repository Capstone: Design Choices and Trade-offs',
        'Portfolio Repository Capstone: Testing and Quality Checks',
        'Portfolio Repository Capstone: Real-World Use Case',
        'Portfolio Repository Capstone: Module Challenge and Review',
    ]),
    'API Development': ('🔌', [
        'API Concepts and HTTP: Core Concepts and Vocabulary',
        'API Concepts and HTTP: How It Works Step by Step',
        'API Concepts and HTTP: Tools, Setup and Workflow',
        'API Concepts and HTTP: Worked Example',
        'API Concepts and HTTP: Guided Hands-On Practice',
        'API Concepts and HTTP: Common Mistakes and Debugging',
        'API Concepts and HTTP: Design Choices and Trade-offs',
        'API Concepts and HTTP: Testing and Quality Checks',
        'API Concepts and HTTP: Real-World Use Case',
        'API Concepts and HTTP: Module Challenge and Review',
        'REST Resource Design: Core Concepts and Vocabulary',
        'REST Resource Design: How It Works Step by Step',
        'REST Resource Design: Tools, Setup and Workflow',
        'REST Resource Design: Worked Example',
        'REST Resource Design: Guided Hands-On Practice',
        'REST Resource Design: Common Mistakes and Debugging',
        'REST Resource Design: Design Choices and Trade-offs',
        'REST Resource Design: Testing and Quality Checks',
        'REST Resource Design: Real-World Use Case',
        'REST Resource Design: Module Challenge and Review',
        'Requests, Responses and JSON: Core Concepts and Vocabulary',
        'Requests, Responses and JSON: How It Works Step by Step',
        'Requests, Responses and JSON: Tools, Setup and Workflow',
        'Requests, Responses and JSON: Worked Example',
        'Requests, Responses and JSON: Guided Hands-On Practice',
        'Requests, Responses and JSON: Common Mistakes and Debugging',
        'Requests, Responses and JSON: Design Choices and Trade-offs',
        'Requests, Responses and JSON: Testing and Quality Checks',
        'Requests, Responses and JSON: Real-World Use Case',
        'Requests, Responses and JSON: Module Challenge and Review',
        'Validation and Error Contracts: Core Concepts and Vocabulary',
        'Validation and Error Contracts: How It Works Step by Step',
        'Validation and Error Contracts: Tools, Setup and Workflow',
        'Validation and Error Contracts: Worked Example',
        'Validation and Error Contracts: Guided Hands-On Practice',
        'Validation and Error Contracts: Common Mistakes and Debugging',
        'Validation and Error Contracts: Design Choices and Trade-offs',
        'Validation and Error Contracts: Testing and Quality Checks',
        'Validation and Error Contracts: Real-World Use Case',
        'Validation and Error Contracts: Module Challenge and Review',
        'Authentication and Authorisation: Core Concepts and Vocabulary',
        'Authentication and Authorisation: How It Works Step by Step',
        'Authentication and Authorisation: Tools, Setup and Workflow',
        'Authentication and Authorisation: Worked Example',
        'Authentication and Authorisation: Guided Hands-On Practice',
        'Authentication and Authorisation: Common Mistakes and Debugging',
        'Authentication and Authorisation: Design Choices and Trade-offs',
        'Authentication and Authorisation: Testing and Quality Checks',
        'Authentication and Authorisation: Real-World Use Case',
        'Authentication and Authorisation: Module Challenge and Review',
        'Pagination, Filtering and Sorting: Core Concepts and Vocabulary',
        'Pagination, Filtering and Sorting: How It Works Step by Step',
        'Pagination, Filtering and Sorting: Tools, Setup and Workflow',
        'Pagination, Filtering and Sorting: Worked Example',
        'Pagination, Filtering and Sorting: Guided Hands-On Practice',
        'Pagination, Filtering and Sorting: Common Mistakes and Debugging',
        'Pagination, Filtering and Sorting: Design Choices and Trade-offs',
        'Pagination, Filtering and Sorting: Testing and Quality Checks',
        'Pagination, Filtering and Sorting: Real-World Use Case',
        'Pagination, Filtering and Sorting: Module Challenge and Review',
        'Persistence and Data Modelling: Core Concepts and Vocabulary',
        'Persistence and Data Modelling: How It Works Step by Step',
        'Persistence and Data Modelling: Tools, Setup and Workflow',
        'Persistence and Data Modelling: Worked Example',
        'Persistence and Data Modelling: Guided Hands-On Practice',
        'Persistence and Data Modelling: Common Mistakes and Debugging',
        'Persistence and Data Modelling: Design Choices and Trade-offs',
        'Persistence and Data Modelling: Testing and Quality Checks',
        'Persistence and Data Modelling: Real-World Use Case',
        'Persistence and Data Modelling: Module Challenge and Review',
        'Documentation and Developer Experience: Core Concepts and Vocabulary',
        'Documentation and Developer Experience: How It Works Step by Step',
        'Documentation and Developer Experience: Tools, Setup and Workflow',
        'Documentation and Developer Experience: Worked Example',
        'Documentation and Developer Experience: Guided Hands-On Practice',
        'Documentation and Developer Experience: Common Mistakes and Debugging',
        'Documentation and Developer Experience: Design Choices and Trade-offs',
        'Documentation and Developer Experience: Testing and Quality Checks',
        'Documentation and Developer Experience: Real-World Use Case',
        'Documentation and Developer Experience: Module Challenge and Review',
        'Testing, Security and Observability: Core Concepts and Vocabulary',
        'Testing, Security and Observability: How It Works Step by Step',
        'Testing, Security and Observability: Tools, Setup and Workflow',
        'Testing, Security and Observability: Worked Example',
        'Testing, Security and Observability: Guided Hands-On Practice',
        'Testing, Security and Observability: Common Mistakes and Debugging',
        'Testing, Security and Observability: Design Choices and Trade-offs',
        'Testing, Security and Observability: Testing and Quality Checks',
        'Testing, Security and Observability: Real-World Use Case',
        'Testing, Security and Observability: Module Challenge and Review',
        'API Capstone: Core Concepts and Vocabulary',
        'API Capstone: How It Works Step by Step',
        'API Capstone: Tools, Setup and Workflow',
        'API Capstone: Worked Example',
        'API Capstone: Guided Hands-On Practice',
        'API Capstone: Common Mistakes and Debugging',
        'API Capstone: Design Choices and Trade-offs',
        'API Capstone: Testing and Quality Checks',
        'API Capstone: Real-World Use Case',
        'API Capstone: Module Challenge and Review',
    ]),
    'Software Testing & Debugging': ('🧪', [
        'Testing Mindset and Test Design: Core Concepts and Vocabulary',
        'Testing Mindset and Test Design: How It Works Step by Step',
        'Testing Mindset and Test Design: Tools, Setup and Workflow',
        'Testing Mindset and Test Design: Worked Example',
        'Testing Mindset and Test Design: Guided Hands-On Practice',
        'Testing Mindset and Test Design: Common Mistakes and Debugging',
        'Testing Mindset and Test Design: Design Choices and Trade-offs',
        'Testing Mindset and Test Design: Testing and Quality Checks',
        'Testing Mindset and Test Design: Real-World Use Case',
        'Testing Mindset and Test Design: Module Challenge and Review',
        'Reproducing and Isolating Bugs: Core Concepts and Vocabulary',
        'Reproducing and Isolating Bugs: How It Works Step by Step',
        'Reproducing and Isolating Bugs: Tools, Setup and Workflow',
        'Reproducing and Isolating Bugs: Worked Example',
        'Reproducing and Isolating Bugs: Guided Hands-On Practice',
        'Reproducing and Isolating Bugs: Common Mistakes and Debugging',
        'Reproducing and Isolating Bugs: Design Choices and Trade-offs',
        'Reproducing and Isolating Bugs: Testing and Quality Checks',
        'Reproducing and Isolating Bugs: Real-World Use Case',
        'Reproducing and Isolating Bugs: Module Challenge and Review',
        'Unit Testing: Core Concepts and Vocabulary',
        'Unit Testing: How It Works Step by Step',
        'Unit Testing: Tools, Setup and Workflow',
        'Unit Testing: Worked Example',
        'Unit Testing: Guided Hands-On Practice',
        'Unit Testing: Common Mistakes and Debugging',
        'Unit Testing: Design Choices and Trade-offs',
        'Unit Testing: Testing and Quality Checks',
        'Unit Testing: Real-World Use Case',
        'Unit Testing: Module Challenge and Review',
        'Fixtures, Mocks and Dependencies: Core Concepts and Vocabulary',
        'Fixtures, Mocks and Dependencies: How It Works Step by Step',
        'Fixtures, Mocks and Dependencies: Tools, Setup and Workflow',
        'Fixtures, Mocks and Dependencies: Worked Example',
        'Fixtures, Mocks and Dependencies: Guided Hands-On Practice',
        'Fixtures, Mocks and Dependencies: Common Mistakes and Debugging',
        'Fixtures, Mocks and Dependencies: Design Choices and Trade-offs',
        'Fixtures, Mocks and Dependencies: Testing and Quality Checks',
        'Fixtures, Mocks and Dependencies: Real-World Use Case',
        'Fixtures, Mocks and Dependencies: Module Challenge and Review',
        'Integration and End-to-End Testing: Core Concepts and Vocabulary',
        'Integration and End-to-End Testing: How It Works Step by Step',
        'Integration and End-to-End Testing: Tools, Setup and Workflow',
        'Integration and End-to-End Testing: Worked Example',
        'Integration and End-to-End Testing: Guided Hands-On Practice',
        'Integration and End-to-End Testing: Common Mistakes and Debugging',
        'Integration and End-to-End Testing: Design Choices and Trade-offs',
        'Integration and End-to-End Testing: Testing and Quality Checks',
        'Integration and End-to-End Testing: Real-World Use Case',
        'Integration and End-to-End Testing: Module Challenge and Review',
        'Debugging Tools and Techniques: Core Concepts and Vocabulary',
        'Debugging Tools and Techniques: How It Works Step by Step',
        'Debugging Tools and Techniques: Tools, Setup and Workflow',
        'Debugging Tools and Techniques: Worked Example',
        'Debugging Tools and Techniques: Guided Hands-On Practice',
        'Debugging Tools and Techniques: Common Mistakes and Debugging',
        'Debugging Tools and Techniques: Design Choices and Trade-offs',
        'Debugging Tools and Techniques: Testing and Quality Checks',
        'Debugging Tools and Techniques: Real-World Use Case',
        'Debugging Tools and Techniques: Module Challenge and Review',
        'Regression and Risk-Based Testing: Core Concepts and Vocabulary',
        'Regression and Risk-Based Testing: How It Works Step by Step',
        'Regression and Risk-Based Testing: Tools, Setup and Workflow',
        'Regression and Risk-Based Testing: Worked Example',
        'Regression and Risk-Based Testing: Guided Hands-On Practice',
        'Regression and Risk-Based Testing: Common Mistakes and Debugging',
        'Regression and Risk-Based Testing: Design Choices and Trade-offs',
        'Regression and Risk-Based Testing: Testing and Quality Checks',
        'Regression and Risk-Based Testing: Real-World Use Case',
        'Regression and Risk-Based Testing: Module Challenge and Review',
        'Coverage and Quality Metrics: Core Concepts and Vocabulary',
        'Coverage and Quality Metrics: How It Works Step by Step',
        'Coverage and Quality Metrics: Tools, Setup and Workflow',
        'Coverage and Quality Metrics: Worked Example',
        'Coverage and Quality Metrics: Guided Hands-On Practice',
        'Coverage and Quality Metrics: Common Mistakes and Debugging',
        'Coverage and Quality Metrics: Design Choices and Trade-offs',
        'Coverage and Quality Metrics: Testing and Quality Checks',
        'Coverage and Quality Metrics: Real-World Use Case',
        'Coverage and Quality Metrics: Module Challenge and Review',
        'Automation and Continuous Integration: Core Concepts and Vocabulary',
        'Automation and Continuous Integration: How It Works Step by Step',
        'Automation and Continuous Integration: Tools, Setup and Workflow',
        'Automation and Continuous Integration: Worked Example',
        'Automation and Continuous Integration: Guided Hands-On Practice',
        'Automation and Continuous Integration: Common Mistakes and Debugging',
        'Automation and Continuous Integration: Design Choices and Trade-offs',
        'Automation and Continuous Integration: Testing and Quality Checks',
        'Automation and Continuous Integration: Real-World Use Case',
        'Automation and Continuous Integration: Module Challenge and Review',
        'Testing Capstone: Core Concepts and Vocabulary',
        'Testing Capstone: How It Works Step by Step',
        'Testing Capstone: Tools, Setup and Workflow',
        'Testing Capstone: Worked Example',
        'Testing Capstone: Guided Hands-On Practice',
        'Testing Capstone: Common Mistakes and Debugging',
        'Testing Capstone: Design Choices and Trade-offs',
        'Testing Capstone: Testing and Quality Checks',
        'Testing Capstone: Real-World Use Case',
        'Testing Capstone: Module Challenge and Review',
    ]),
    'System Design Fundamentals': ('🏛️', [
        'Requirements and Constraints: Core Concepts and Vocabulary',
        'Requirements and Constraints: How It Works Step by Step',
        'Requirements and Constraints: Tools, Setup and Workflow',
        'Requirements and Constraints: Worked Example',
        'Requirements and Constraints: Guided Hands-On Practice',
        'Requirements and Constraints: Common Mistakes and Debugging',
        'Requirements and Constraints: Design Choices and Trade-offs',
        'Requirements and Constraints: Testing and Quality Checks',
        'Requirements and Constraints: Real-World Use Case',
        'Requirements and Constraints: Module Challenge and Review',
        'Architecture and Service Boundaries: Core Concepts and Vocabulary',
        'Architecture and Service Boundaries: How It Works Step by Step',
        'Architecture and Service Boundaries: Tools, Setup and Workflow',
        'Architecture and Service Boundaries: Worked Example',
        'Architecture and Service Boundaries: Guided Hands-On Practice',
        'Architecture and Service Boundaries: Common Mistakes and Debugging',
        'Architecture and Service Boundaries: Design Choices and Trade-offs',
        'Architecture and Service Boundaries: Testing and Quality Checks',
        'Architecture and Service Boundaries: Real-World Use Case',
        'Architecture and Service Boundaries: Module Challenge and Review',
        'API and Data Contracts: Core Concepts and Vocabulary',
        'API and Data Contracts: How It Works Step by Step',
        'API and Data Contracts: Tools, Setup and Workflow',
        'API and Data Contracts: Worked Example',
        'API and Data Contracts: Guided Hands-On Practice',
        'API and Data Contracts: Common Mistakes and Debugging',
        'API and Data Contracts: Design Choices and Trade-offs',
        'API and Data Contracts: Testing and Quality Checks',
        'API and Data Contracts: Real-World Use Case',
        'API and Data Contracts: Module Challenge and Review',
        'Database Design and Storage: Core Concepts and Vocabulary',
        'Database Design and Storage: How It Works Step by Step',
        'Database Design and Storage: Tools, Setup and Workflow',
        'Database Design and Storage: Worked Example',
        'Database Design and Storage: Guided Hands-On Practice',
        'Database Design and Storage: Common Mistakes and Debugging',
        'Database Design and Storage: Design Choices and Trade-offs',
        'Database Design and Storage: Testing and Quality Checks',
        'Database Design and Storage: Real-World Use Case',
        'Database Design and Storage: Module Challenge and Review',
        'Caching and Performance: Core Concepts and Vocabulary',
        'Caching and Performance: How It Works Step by Step',
        'Caching and Performance: Tools, Setup and Workflow',
        'Caching and Performance: Worked Example',
        'Caching and Performance: Guided Hands-On Practice',
        'Caching and Performance: Common Mistakes and Debugging',
        'Caching and Performance: Design Choices and Trade-offs',
        'Caching and Performance: Testing and Quality Checks',
        'Caching and Performance: Real-World Use Case',
        'Caching and Performance: Module Challenge and Review',
        'Queues and Asynchronous Work: Core Concepts and Vocabulary',
        'Queues and Asynchronous Work: How It Works Step by Step',
        'Queues and Asynchronous Work: Tools, Setup and Workflow',
        'Queues and Asynchronous Work: Worked Example',
        'Queues and Asynchronous Work: Guided Hands-On Practice',
        'Queues and Asynchronous Work: Common Mistakes and Debugging',
        'Queues and Asynchronous Work: Design Choices and Trade-offs',
        'Queues and Asynchronous Work: Testing and Quality Checks',
        'Queues and Asynchronous Work: Real-World Use Case',
        'Queues and Asynchronous Work: Module Challenge and Review',
        'Scaling and Traffic Management: Core Concepts and Vocabulary',
        'Scaling and Traffic Management: How It Works Step by Step',
        'Scaling and Traffic Management: Tools, Setup and Workflow',
        'Scaling and Traffic Management: Worked Example',
        'Scaling and Traffic Management: Guided Hands-On Practice',
        'Scaling and Traffic Management: Common Mistakes and Debugging',
        'Scaling and Traffic Management: Design Choices and Trade-offs',
        'Scaling and Traffic Management: Testing and Quality Checks',
        'Scaling and Traffic Management: Real-World Use Case',
        'Scaling and Traffic Management: Module Challenge and Review',
        'Reliability and Resilience: Core Concepts and Vocabulary',
        'Reliability and Resilience: How It Works Step by Step',
        'Reliability and Resilience: Tools, Setup and Workflow',
        'Reliability and Resilience: Worked Example',
        'Reliability and Resilience: Guided Hands-On Practice',
        'Reliability and Resilience: Common Mistakes and Debugging',
        'Reliability and Resilience: Design Choices and Trade-offs',
        'Reliability and Resilience: Testing and Quality Checks',
        'Reliability and Resilience: Real-World Use Case',
        'Reliability and Resilience: Module Challenge and Review',
        'Security and Observability: Core Concepts and Vocabulary',
        'Security and Observability: How It Works Step by Step',
        'Security and Observability: Tools, Setup and Workflow',
        'Security and Observability: Worked Example',
        'Security and Observability: Guided Hands-On Practice',
        'Security and Observability: Common Mistakes and Debugging',
        'Security and Observability: Design Choices and Trade-offs',
        'Security and Observability: Testing and Quality Checks',
        'Security and Observability: Real-World Use Case',
        'Security and Observability: Module Challenge and Review',
        'System Design Capstone: Core Concepts and Vocabulary',
        'System Design Capstone: How It Works Step by Step',
        'System Design Capstone: Tools, Setup and Workflow',
        'System Design Capstone: Worked Example',
        'System Design Capstone: Guided Hands-On Practice',
        'System Design Capstone: Common Mistakes and Debugging',
        'System Design Capstone: Design Choices and Trade-offs',
        'System Design Capstone: Testing and Quality Checks',
        'System Design Capstone: Real-World Use Case',
        'System Design Capstone: Module Challenge and Review',
    ]),
    'Cloud Computing': ('☁️', [
        'Cloud Concepts and Service Models: Core Concepts and Vocabulary',
        'Cloud Concepts and Service Models: How It Works Step by Step',
        'Cloud Concepts and Service Models: Tools, Setup and Workflow',
        'Cloud Concepts and Service Models: Worked Example',
        'Cloud Concepts and Service Models: Guided Hands-On Practice',
        'Cloud Concepts and Service Models: Common Mistakes and Debugging',
        'Cloud Concepts and Service Models: Design Choices and Trade-offs',
        'Cloud Concepts and Service Models: Testing and Quality Checks',
        'Cloud Concepts and Service Models: Real-World Use Case',
        'Cloud Concepts and Service Models: Module Challenge and Review',
        'Regions, Zones and Infrastructure: Core Concepts and Vocabulary',
        'Regions, Zones and Infrastructure: How It Works Step by Step',
        'Regions, Zones and Infrastructure: Tools, Setup and Workflow',
        'Regions, Zones and Infrastructure: Worked Example',
        'Regions, Zones and Infrastructure: Guided Hands-On Practice',
        'Regions, Zones and Infrastructure: Common Mistakes and Debugging',
        'Regions, Zones and Infrastructure: Design Choices and Trade-offs',
        'Regions, Zones and Infrastructure: Testing and Quality Checks',
        'Regions, Zones and Infrastructure: Real-World Use Case',
        'Regions, Zones and Infrastructure: Module Challenge and Review',
        'Compute and Runtime Choices: Core Concepts and Vocabulary',
        'Compute and Runtime Choices: How It Works Step by Step',
        'Compute and Runtime Choices: Tools, Setup and Workflow',
        'Compute and Runtime Choices: Worked Example',
        'Compute and Runtime Choices: Guided Hands-On Practice',
        'Compute and Runtime Choices: Common Mistakes and Debugging',
        'Compute and Runtime Choices: Design Choices and Trade-offs',
        'Compute and Runtime Choices: Testing and Quality Checks',
        'Compute and Runtime Choices: Real-World Use Case',
        'Compute and Runtime Choices: Module Challenge and Review',
        'Storage and Data Services: Core Concepts and Vocabulary',
        'Storage and Data Services: How It Works Step by Step',
        'Storage and Data Services: Tools, Setup and Workflow',
        'Storage and Data Services: Worked Example',
        'Storage and Data Services: Guided Hands-On Practice',
        'Storage and Data Services: Common Mistakes and Debugging',
        'Storage and Data Services: Design Choices and Trade-offs',
        'Storage and Data Services: Testing and Quality Checks',
        'Storage and Data Services: Real-World Use Case',
        'Storage and Data Services: Module Challenge and Review',
        'Networking and Connectivity: Core Concepts and Vocabulary',
        'Networking and Connectivity: How It Works Step by Step',
        'Networking and Connectivity: Tools, Setup and Workflow',
        'Networking and Connectivity: Worked Example',
        'Networking and Connectivity: Guided Hands-On Practice',
        'Networking and Connectivity: Common Mistakes and Debugging',
        'Networking and Connectivity: Design Choices and Trade-offs',
        'Networking and Connectivity: Testing and Quality Checks',
        'Networking and Connectivity: Real-World Use Case',
        'Networking and Connectivity: Module Challenge and Review',
        'Identity and Access Management: Core Concepts and Vocabulary',
        'Identity and Access Management: How It Works Step by Step',
        'Identity and Access Management: Tools, Setup and Workflow',
        'Identity and Access Management: Worked Example',
        'Identity and Access Management: Guided Hands-On Practice',
        'Identity and Access Management: Common Mistakes and Debugging',
        'Identity and Access Management: Design Choices and Trade-offs',
        'Identity and Access Management: Testing and Quality Checks',
        'Identity and Access Management: Real-World Use Case',
        'Identity and Access Management: Module Challenge and Review',
        'Deployment and Configuration: Core Concepts and Vocabulary',
        'Deployment and Configuration: How It Works Step by Step',
        'Deployment and Configuration: Tools, Setup and Workflow',
        'Deployment and Configuration: Worked Example',
        'Deployment and Configuration: Guided Hands-On Practice',
        'Deployment and Configuration: Common Mistakes and Debugging',
        'Deployment and Configuration: Design Choices and Trade-offs',
        'Deployment and Configuration: Testing and Quality Checks',
        'Deployment and Configuration: Real-World Use Case',
        'Deployment and Configuration: Module Challenge and Review',
        'Monitoring and Reliability: Core Concepts and Vocabulary',
        'Monitoring and Reliability: How It Works Step by Step',
        'Monitoring and Reliability: Tools, Setup and Workflow',
        'Monitoring and Reliability: Worked Example',
        'Monitoring and Reliability: Guided Hands-On Practice',
        'Monitoring and Reliability: Common Mistakes and Debugging',
        'Monitoring and Reliability: Design Choices and Trade-offs',
        'Monitoring and Reliability: Testing and Quality Checks',
        'Monitoring and Reliability: Real-World Use Case',
        'Monitoring and Reliability: Module Challenge and Review',
        'Security and Cost Management: Core Concepts and Vocabulary',
        'Security and Cost Management: How It Works Step by Step',
        'Security and Cost Management: Tools, Setup and Workflow',
        'Security and Cost Management: Worked Example',
        'Security and Cost Management: Guided Hands-On Practice',
        'Security and Cost Management: Common Mistakes and Debugging',
        'Security and Cost Management: Design Choices and Trade-offs',
        'Security and Cost Management: Testing and Quality Checks',
        'Security and Cost Management: Real-World Use Case',
        'Security and Cost Management: Module Challenge and Review',
        'Cloud Project Capstone: Core Concepts and Vocabulary',
        'Cloud Project Capstone: How It Works Step by Step',
        'Cloud Project Capstone: Tools, Setup and Workflow',
        'Cloud Project Capstone: Worked Example',
        'Cloud Project Capstone: Guided Hands-On Practice',
        'Cloud Project Capstone: Common Mistakes and Debugging',
        'Cloud Project Capstone: Design Choices and Trade-offs',
        'Cloud Project Capstone: Testing and Quality Checks',
        'Cloud Project Capstone: Real-World Use Case',
        'Cloud Project Capstone: Module Challenge and Review',
    ]),
    'Linux Fundamentals': ('🐧', [
        'Linux Environment and Shell: Core Concepts and Vocabulary',
        'Linux Environment and Shell: How It Works Step by Step',
        'Linux Environment and Shell: Tools, Setup and Workflow',
        'Linux Environment and Shell: Worked Example',
        'Linux Environment and Shell: Guided Hands-On Practice',
        'Linux Environment and Shell: Common Mistakes and Debugging',
        'Linux Environment and Shell: Design Choices and Trade-offs',
        'Linux Environment and Shell: Testing and Quality Checks',
        'Linux Environment and Shell: Real-World Use Case',
        'Linux Environment and Shell: Module Challenge and Review',
        'Filesystem Navigation: Core Concepts and Vocabulary',
        'Filesystem Navigation: How It Works Step by Step',
        'Filesystem Navigation: Tools, Setup and Workflow',
        'Filesystem Navigation: Worked Example',
        'Filesystem Navigation: Guided Hands-On Practice',
        'Filesystem Navigation: Common Mistakes and Debugging',
        'Filesystem Navigation: Design Choices and Trade-offs',
        'Filesystem Navigation: Testing and Quality Checks',
        'Filesystem Navigation: Real-World Use Case',
        'Filesystem Navigation: Module Challenge and Review',
        'Files, Streams and Text Tools: Core Concepts and Vocabulary',
        'Files, Streams and Text Tools: How It Works Step by Step',
        'Files, Streams and Text Tools: Tools, Setup and Workflow',
        'Files, Streams and Text Tools: Worked Example',
        'Files, Streams and Text Tools: Guided Hands-On Practice',
        'Files, Streams and Text Tools: Common Mistakes and Debugging',
        'Files, Streams and Text Tools: Design Choices and Trade-offs',
        'Files, Streams and Text Tools: Testing and Quality Checks',
        'Files, Streams and Text Tools: Real-World Use Case',
        'Files, Streams and Text Tools: Module Challenge and Review',
        'Permissions and Ownership: Core Concepts and Vocabulary',
        'Permissions and Ownership: How It Works Step by Step',
        'Permissions and Ownership: Tools, Setup and Workflow',
        'Permissions and Ownership: Worked Example',
        'Permissions and Ownership: Guided Hands-On Practice',
        'Permissions and Ownership: Common Mistakes and Debugging',
        'Permissions and Ownership: Design Choices and Trade-offs',
        'Permissions and Ownership: Testing and Quality Checks',
        'Permissions and Ownership: Real-World Use Case',
        'Permissions and Ownership: Module Challenge and Review',
        'Processes and Resource Management: Core Concepts and Vocabulary',
        'Processes and Resource Management: How It Works Step by Step',
        'Processes and Resource Management: Tools, Setup and Workflow',
        'Processes and Resource Management: Worked Example',
        'Processes and Resource Management: Guided Hands-On Practice',
        'Processes and Resource Management: Common Mistakes and Debugging',
        'Processes and Resource Management: Design Choices and Trade-offs',
        'Processes and Resource Management: Testing and Quality Checks',
        'Processes and Resource Management: Real-World Use Case',
        'Processes and Resource Management: Module Challenge and Review',
        'Pipes, Redirection and Filters: Core Concepts and Vocabulary',
        'Pipes, Redirection and Filters: How It Works Step by Step',
        'Pipes, Redirection and Filters: Tools, Setup and Workflow',
        'Pipes, Redirection and Filters: Worked Example',
        'Pipes, Redirection and Filters: Guided Hands-On Practice',
        'Pipes, Redirection and Filters: Common Mistakes and Debugging',
        'Pipes, Redirection and Filters: Design Choices and Trade-offs',
        'Pipes, Redirection and Filters: Testing and Quality Checks',
        'Pipes, Redirection and Filters: Real-World Use Case',
        'Pipes, Redirection and Filters: Module Challenge and Review',
        'Shell Scripting: Core Concepts and Vocabulary',
        'Shell Scripting: How It Works Step by Step',
        'Shell Scripting: Tools, Setup and Workflow',
        'Shell Scripting: Worked Example',
        'Shell Scripting: Guided Hands-On Practice',
        'Shell Scripting: Common Mistakes and Debugging',
        'Shell Scripting: Design Choices and Trade-offs',
        'Shell Scripting: Testing and Quality Checks',
        'Shell Scripting: Real-World Use Case',
        'Shell Scripting: Module Challenge and Review',
        'Packages and Software Management: Core Concepts and Vocabulary',
        'Packages and Software Management: How It Works Step by Step',
        'Packages and Software Management: Tools, Setup and Workflow',
        'Packages and Software Management: Worked Example',
        'Packages and Software Management: Guided Hands-On Practice',
        'Packages and Software Management: Common Mistakes and Debugging',
        'Packages and Software Management: Design Choices and Trade-offs',
        'Packages and Software Management: Testing and Quality Checks',
        'Packages and Software Management: Real-World Use Case',
        'Packages and Software Management: Module Challenge and Review',
        'Networking and Remote Access: Core Concepts and Vocabulary',
        'Networking and Remote Access: How It Works Step by Step',
        'Networking and Remote Access: Tools, Setup and Workflow',
        'Networking and Remote Access: Worked Example',
        'Networking and Remote Access: Guided Hands-On Practice',
        'Networking and Remote Access: Common Mistakes and Debugging',
        'Networking and Remote Access: Design Choices and Trade-offs',
        'Networking and Remote Access: Testing and Quality Checks',
        'Networking and Remote Access: Real-World Use Case',
        'Networking and Remote Access: Module Challenge and Review',
        'Linux Operations Capstone: Core Concepts and Vocabulary',
        'Linux Operations Capstone: How It Works Step by Step',
        'Linux Operations Capstone: Tools, Setup and Workflow',
        'Linux Operations Capstone: Worked Example',
        'Linux Operations Capstone: Guided Hands-On Practice',
        'Linux Operations Capstone: Common Mistakes and Debugging',
        'Linux Operations Capstone: Design Choices and Trade-offs',
        'Linux Operations Capstone: Testing and Quality Checks',
        'Linux Operations Capstone: Real-World Use Case',
        'Linux Operations Capstone: Module Challenge and Review',
    ]),
    'Computer Networking': ('🌐', [
        'Network Models and Fundamentals: Core Concepts and Vocabulary',
        'Network Models and Fundamentals: How It Works Step by Step',
        'Network Models and Fundamentals: Tools, Setup and Workflow',
        'Network Models and Fundamentals: Worked Example',
        'Network Models and Fundamentals: Guided Hands-On Practice',
        'Network Models and Fundamentals: Common Mistakes and Debugging',
        'Network Models and Fundamentals: Design Choices and Trade-offs',
        'Network Models and Fundamentals: Testing and Quality Checks',
        'Network Models and Fundamentals: Real-World Use Case',
        'Network Models and Fundamentals: Module Challenge and Review',
        'Ethernet, MAC and Switching: Core Concepts and Vocabulary',
        'Ethernet, MAC and Switching: How It Works Step by Step',
        'Ethernet, MAC and Switching: Tools, Setup and Workflow',
        'Ethernet, MAC and Switching: Worked Example',
        'Ethernet, MAC and Switching: Guided Hands-On Practice',
        'Ethernet, MAC and Switching: Common Mistakes and Debugging',
        'Ethernet, MAC and Switching: Design Choices and Trade-offs',
        'Ethernet, MAC and Switching: Testing and Quality Checks',
        'Ethernet, MAC and Switching: Real-World Use Case',
        'Ethernet, MAC and Switching: Module Challenge and Review',
        'IP Addressing and Subnetting: Core Concepts and Vocabulary',
        'IP Addressing and Subnetting: How It Works Step by Step',
        'IP Addressing and Subnetting: Tools, Setup and Workflow',
        'IP Addressing and Subnetting: Worked Example',
        'IP Addressing and Subnetting: Guided Hands-On Practice',
        'IP Addressing and Subnetting: Common Mistakes and Debugging',
        'IP Addressing and Subnetting: Design Choices and Trade-offs',
        'IP Addressing and Subnetting: Testing and Quality Checks',
        'IP Addressing and Subnetting: Real-World Use Case',
        'IP Addressing and Subnetting: Module Challenge and Review',
        'Routing and Gateways: Core Concepts and Vocabulary',
        'Routing and Gateways: How It Works Step by Step',
        'Routing and Gateways: Tools, Setup and Workflow',
        'Routing and Gateways: Worked Example',
        'Routing and Gateways: Guided Hands-On Practice',
        'Routing and Gateways: Common Mistakes and Debugging',
        'Routing and Gateways: Design Choices and Trade-offs',
        'Routing and Gateways: Testing and Quality Checks',
        'Routing and Gateways: Real-World Use Case',
        'Routing and Gateways: Module Challenge and Review',
        'DNS and Name Resolution: Core Concepts and Vocabulary',
        'DNS and Name Resolution: How It Works Step by Step',
        'DNS and Name Resolution: Tools, Setup and Workflow',
        'DNS and Name Resolution: Worked Example',
        'DNS and Name Resolution: Guided Hands-On Practice',
        'DNS and Name Resolution: Common Mistakes and Debugging',
        'DNS and Name Resolution: Design Choices and Trade-offs',
        'DNS and Name Resolution: Testing and Quality Checks',
        'DNS and Name Resolution: Real-World Use Case',
        'DNS and Name Resolution: Module Challenge and Review',
        'Transport Protocols and Ports: Core Concepts and Vocabulary',
        'Transport Protocols and Ports: How It Works Step by Step',
        'Transport Protocols and Ports: Tools, Setup and Workflow',
        'Transport Protocols and Ports: Worked Example',
        'Transport Protocols and Ports: Guided Hands-On Practice',
        'Transport Protocols and Ports: Common Mistakes and Debugging',
        'Transport Protocols and Ports: Design Choices and Trade-offs',
        'Transport Protocols and Ports: Testing and Quality Checks',
        'Transport Protocols and Ports: Real-World Use Case',
        'Transport Protocols and Ports: Module Challenge and Review',
        'HTTP, TLS and Web Traffic: Core Concepts and Vocabulary',
        'HTTP, TLS and Web Traffic: How It Works Step by Step',
        'HTTP, TLS and Web Traffic: Tools, Setup and Workflow',
        'HTTP, TLS and Web Traffic: Worked Example',
        'HTTP, TLS and Web Traffic: Guided Hands-On Practice',
        'HTTP, TLS and Web Traffic: Common Mistakes and Debugging',
        'HTTP, TLS and Web Traffic: Design Choices and Trade-offs',
        'HTTP, TLS and Web Traffic: Testing and Quality Checks',
        'HTTP, TLS and Web Traffic: Real-World Use Case',
        'HTTP, TLS and Web Traffic: Module Challenge and Review',
        'Wireless and Network Services: Core Concepts and Vocabulary',
        'Wireless and Network Services: How It Works Step by Step',
        'Wireless and Network Services: Tools, Setup and Workflow',
        'Wireless and Network Services: Worked Example',
        'Wireless and Network Services: Guided Hands-On Practice',
        'Wireless and Network Services: Common Mistakes and Debugging',
        'Wireless and Network Services: Design Choices and Trade-offs',
        'Wireless and Network Services: Testing and Quality Checks',
        'Wireless and Network Services: Real-World Use Case',
        'Wireless and Network Services: Module Challenge and Review',
        'Monitoring and Troubleshooting: Core Concepts and Vocabulary',
        'Monitoring and Troubleshooting: How It Works Step by Step',
        'Monitoring and Troubleshooting: Tools, Setup and Workflow',
        'Monitoring and Troubleshooting: Worked Example',
        'Monitoring and Troubleshooting: Guided Hands-On Practice',
        'Monitoring and Troubleshooting: Common Mistakes and Debugging',
        'Monitoring and Troubleshooting: Design Choices and Trade-offs',
        'Monitoring and Troubleshooting: Testing and Quality Checks',
        'Monitoring and Troubleshooting: Real-World Use Case',
        'Monitoring and Troubleshooting: Module Challenge and Review',
        'Networking Lab Capstone: Core Concepts and Vocabulary',
        'Networking Lab Capstone: How It Works Step by Step',
        'Networking Lab Capstone: Tools, Setup and Workflow',
        'Networking Lab Capstone: Worked Example',
        'Networking Lab Capstone: Guided Hands-On Practice',
        'Networking Lab Capstone: Common Mistakes and Debugging',
        'Networking Lab Capstone: Design Choices and Trade-offs',
        'Networking Lab Capstone: Testing and Quality Checks',
        'Networking Lab Capstone: Real-World Use Case',
        'Networking Lab Capstone: Module Challenge and Review',
    ]),
    'Ethical Hacking Fundamentals': ('🛡️', [
        'Ethics, Scope and Permission: Core Concepts and Vocabulary',
        'Ethics, Scope and Permission: How It Works Step by Step',
        'Ethics, Scope and Permission: Tools, Setup and Workflow',
        'Ethics, Scope and Permission: Worked Example',
        'Ethics, Scope and Permission: Guided Hands-On Practice',
        'Ethics, Scope and Permission: Common Mistakes and Debugging',
        'Ethics, Scope and Permission: Design Choices and Trade-offs',
        'Ethics, Scope and Permission: Testing and Quality Checks',
        'Ethics, Scope and Permission: Real-World Use Case',
        'Ethics, Scope and Permission: Module Challenge and Review',
        'Security Fundamentals and Threats: Core Concepts and Vocabulary',
        'Security Fundamentals and Threats: How It Works Step by Step',
        'Security Fundamentals and Threats: Tools, Setup and Workflow',
        'Security Fundamentals and Threats: Worked Example',
        'Security Fundamentals and Threats: Guided Hands-On Practice',
        'Security Fundamentals and Threats: Common Mistakes and Debugging',
        'Security Fundamentals and Threats: Design Choices and Trade-offs',
        'Security Fundamentals and Threats: Testing and Quality Checks',
        'Security Fundamentals and Threats: Real-World Use Case',
        'Security Fundamentals and Threats: Module Challenge and Review',
        'Asset Discovery and Reconnaissance: Core Concepts and Vocabulary',
        'Asset Discovery and Reconnaissance: How It Works Step by Step',
        'Asset Discovery and Reconnaissance: Tools, Setup and Workflow',
        'Asset Discovery and Reconnaissance: Worked Example',
        'Asset Discovery and Reconnaissance: Guided Hands-On Practice',
        'Asset Discovery and Reconnaissance: Common Mistakes and Debugging',
        'Asset Discovery and Reconnaissance: Design Choices and Trade-offs',
        'Asset Discovery and Reconnaissance: Testing and Quality Checks',
        'Asset Discovery and Reconnaissance: Real-World Use Case',
        'Asset Discovery and Reconnaissance: Module Challenge and Review',
        'Web Application Security Concepts: Core Concepts and Vocabulary',
        'Web Application Security Concepts: How It Works Step by Step',
        'Web Application Security Concepts: Tools, Setup and Workflow',
        'Web Application Security Concepts: Worked Example',
        'Web Application Security Concepts: Guided Hands-On Practice',
        'Web Application Security Concepts: Common Mistakes and Debugging',
        'Web Application Security Concepts: Design Choices and Trade-offs',
        'Web Application Security Concepts: Testing and Quality Checks',
        'Web Application Security Concepts: Real-World Use Case',
        'Web Application Security Concepts: Module Challenge and Review',
        'Identity and Access Testing: Core Concepts and Vocabulary',
        'Identity and Access Testing: How It Works Step by Step',
        'Identity and Access Testing: Tools, Setup and Workflow',
        'Identity and Access Testing: Worked Example',
        'Identity and Access Testing: Guided Hands-On Practice',
        'Identity and Access Testing: Common Mistakes and Debugging',
        'Identity and Access Testing: Design Choices and Trade-offs',
        'Identity and Access Testing: Testing and Quality Checks',
        'Identity and Access Testing: Real-World Use Case',
        'Identity and Access Testing: Module Challenge and Review',
        'Network Security Assessment: Core Concepts and Vocabulary',
        'Network Security Assessment: How It Works Step by Step',
        'Network Security Assessment: Tools, Setup and Workflow',
        'Network Security Assessment: Worked Example',
        'Network Security Assessment: Guided Hands-On Practice',
        'Network Security Assessment: Common Mistakes and Debugging',
        'Network Security Assessment: Design Choices and Trade-offs',
        'Network Security Assessment: Testing and Quality Checks',
        'Network Security Assessment: Real-World Use Case',
        'Network Security Assessment: Module Challenge and Review',
        'Safe Lab and Tool Practice: Core Concepts and Vocabulary',
        'Safe Lab and Tool Practice: How It Works Step by Step',
        'Safe Lab and Tool Practice: Tools, Setup and Workflow',
        'Safe Lab and Tool Practice: Worked Example',
        'Safe Lab and Tool Practice: Guided Hands-On Practice',
        'Safe Lab and Tool Practice: Common Mistakes and Debugging',
        'Safe Lab and Tool Practice: Design Choices and Trade-offs',
        'Safe Lab and Tool Practice: Testing and Quality Checks',
        'Safe Lab and Tool Practice: Real-World Use Case',
        'Safe Lab and Tool Practice: Module Challenge and Review',
        'Evidence and Risk Rating: Core Concepts and Vocabulary',
        'Evidence and Risk Rating: How It Works Step by Step',
        'Evidence and Risk Rating: Tools, Setup and Workflow',
        'Evidence and Risk Rating: Worked Example',
        'Evidence and Risk Rating: Guided Hands-On Practice',
        'Evidence and Risk Rating: Common Mistakes and Debugging',
        'Evidence and Risk Rating: Design Choices and Trade-offs',
        'Evidence and Risk Rating: Testing and Quality Checks',
        'Evidence and Risk Rating: Real-World Use Case',
        'Evidence and Risk Rating: Module Challenge and Review',
        'Remediation and Retesting: Core Concepts and Vocabulary',
        'Remediation and Retesting: How It Works Step by Step',
        'Remediation and Retesting: Tools, Setup and Workflow',
        'Remediation and Retesting: Worked Example',
        'Remediation and Retesting: Guided Hands-On Practice',
        'Remediation and Retesting: Common Mistakes and Debugging',
        'Remediation and Retesting: Design Choices and Trade-offs',
        'Remediation and Retesting: Testing and Quality Checks',
        'Remediation and Retesting: Real-World Use Case',
        'Remediation and Retesting: Module Challenge and Review',
        'Defensive Assessment Capstone: Core Concepts and Vocabulary',
        'Defensive Assessment Capstone: How It Works Step by Step',
        'Defensive Assessment Capstone: Tools, Setup and Workflow',
        'Defensive Assessment Capstone: Worked Example',
        'Defensive Assessment Capstone: Guided Hands-On Practice',
        'Defensive Assessment Capstone: Common Mistakes and Debugging',
        'Defensive Assessment Capstone: Design Choices and Trade-offs',
        'Defensive Assessment Capstone: Testing and Quality Checks',
        'Defensive Assessment Capstone: Real-World Use Case',
        'Defensive Assessment Capstone: Module Challenge and Review',
    ]),
    'Secure Software Development': ('🔒', [
        'Secure Development Lifecycle: Core Concepts and Vocabulary',
        'Secure Development Lifecycle: How It Works Step by Step',
        'Secure Development Lifecycle: Tools, Setup and Workflow',
        'Secure Development Lifecycle: Worked Example',
        'Secure Development Lifecycle: Guided Hands-On Practice',
        'Secure Development Lifecycle: Common Mistakes and Debugging',
        'Secure Development Lifecycle: Design Choices and Trade-offs',
        'Secure Development Lifecycle: Testing and Quality Checks',
        'Secure Development Lifecycle: Real-World Use Case',
        'Secure Development Lifecycle: Module Challenge and Review',
        'Threat Modelling and Risk: Core Concepts and Vocabulary',
        'Threat Modelling and Risk: How It Works Step by Step',
        'Threat Modelling and Risk: Tools, Setup and Workflow',
        'Threat Modelling and Risk: Worked Example',
        'Threat Modelling and Risk: Guided Hands-On Practice',
        'Threat Modelling and Risk: Common Mistakes and Debugging',
        'Threat Modelling and Risk: Design Choices and Trade-offs',
        'Threat Modelling and Risk: Testing and Quality Checks',
        'Threat Modelling and Risk: Real-World Use Case',
        'Threat Modelling and Risk: Module Challenge and Review',
        'Input Validation and Output Handling: Core Concepts and Vocabulary',
        'Input Validation and Output Handling: How It Works Step by Step',
        'Input Validation and Output Handling: Tools, Setup and Workflow',
        'Input Validation and Output Handling: Worked Example',
        'Input Validation and Output Handling: Guided Hands-On Practice',
        'Input Validation and Output Handling: Common Mistakes and Debugging',
        'Input Validation and Output Handling: Design Choices and Trade-offs',
        'Input Validation and Output Handling: Testing and Quality Checks',
        'Input Validation and Output Handling: Real-World Use Case',
        'Input Validation and Output Handling: Module Challenge and Review',
        'Authentication and Session Security: Core Concepts and Vocabulary',
        'Authentication and Session Security: How It Works Step by Step',
        'Authentication and Session Security: Tools, Setup and Workflow',
        'Authentication and Session Security: Worked Example',
        'Authentication and Session Security: Guided Hands-On Practice',
        'Authentication and Session Security: Common Mistakes and Debugging',
        'Authentication and Session Security: Design Choices and Trade-offs',
        'Authentication and Session Security: Testing and Quality Checks',
        'Authentication and Session Security: Real-World Use Case',
        'Authentication and Session Security: Module Challenge and Review',
        'Authorisation and Access Control: Core Concepts and Vocabulary',
        'Authorisation and Access Control: How It Works Step by Step',
        'Authorisation and Access Control: Tools, Setup and Workflow',
        'Authorisation and Access Control: Worked Example',
        'Authorisation and Access Control: Guided Hands-On Practice',
        'Authorisation and Access Control: Common Mistakes and Debugging',
        'Authorisation and Access Control: Design Choices and Trade-offs',
        'Authorisation and Access Control: Testing and Quality Checks',
        'Authorisation and Access Control: Real-World Use Case',
        'Authorisation and Access Control: Module Challenge and Review',
        'Secrets and Dependency Management: Core Concepts and Vocabulary',
        'Secrets and Dependency Management: How It Works Step by Step',
        'Secrets and Dependency Management: Tools, Setup and Workflow',
        'Secrets and Dependency Management: Worked Example',
        'Secrets and Dependency Management: Guided Hands-On Practice',
        'Secrets and Dependency Management: Common Mistakes and Debugging',
        'Secrets and Dependency Management: Design Choices and Trade-offs',
        'Secrets and Dependency Management: Testing and Quality Checks',
        'Secrets and Dependency Management: Real-World Use Case',
        'Secrets and Dependency Management: Module Challenge and Review',
        'Data Protection and Cryptography Basics: Core Concepts and Vocabulary',
        'Data Protection and Cryptography Basics: How It Works Step by Step',
        'Data Protection and Cryptography Basics: Tools, Setup and Workflow',
        'Data Protection and Cryptography Basics: Worked Example',
        'Data Protection and Cryptography Basics: Guided Hands-On Practice',
        'Data Protection and Cryptography Basics: Common Mistakes and Debugging',
        'Data Protection and Cryptography Basics: Design Choices and Trade-offs',
        'Data Protection and Cryptography Basics: Testing and Quality Checks',
        'Data Protection and Cryptography Basics: Real-World Use Case',
        'Data Protection and Cryptography Basics: Module Challenge and Review',
        'Logging and Error Handling: Core Concepts and Vocabulary',
        'Logging and Error Handling: How It Works Step by Step',
        'Logging and Error Handling: Tools, Setup and Workflow',
        'Logging and Error Handling: Worked Example',
        'Logging and Error Handling: Guided Hands-On Practice',
        'Logging and Error Handling: Common Mistakes and Debugging',
        'Logging and Error Handling: Design Choices and Trade-offs',
        'Logging and Error Handling: Testing and Quality Checks',
        'Logging and Error Handling: Real-World Use Case',
        'Logging and Error Handling: Module Challenge and Review',
        'Security Testing and Review: Core Concepts and Vocabulary',
        'Security Testing and Review: How It Works Step by Step',
        'Security Testing and Review: Tools, Setup and Workflow',
        'Security Testing and Review: Worked Example',
        'Security Testing and Review: Guided Hands-On Practice',
        'Security Testing and Review: Common Mistakes and Debugging',
        'Security Testing and Review: Design Choices and Trade-offs',
        'Security Testing and Review: Testing and Quality Checks',
        'Security Testing and Review: Real-World Use Case',
        'Security Testing and Review: Module Challenge and Review',
        'Secure Software Capstone: Core Concepts and Vocabulary',
        'Secure Software Capstone: How It Works Step by Step',
        'Secure Software Capstone: Tools, Setup and Workflow',
        'Secure Software Capstone: Worked Example',
        'Secure Software Capstone: Guided Hands-On Practice',
        'Secure Software Capstone: Common Mistakes and Debugging',
        'Secure Software Capstone: Design Choices and Trade-offs',
        'Secure Software Capstone: Testing and Quality Checks',
        'Secure Software Capstone: Real-World Use Case',
        'Secure Software Capstone: Module Challenge and Review',
    ]),
    'Advanced SQL': ('🗄️', [
        'Advanced Query Foundations: Core Concepts and Vocabulary',
        'Advanced Query Foundations: How It Works Step by Step',
        'Advanced Query Foundations: Tools, Setup and Workflow',
        'Advanced Query Foundations: Worked Example',
        'Advanced Query Foundations: Guided Hands-On Practice',
        'Advanced Query Foundations: Common Mistakes and Debugging',
        'Advanced Query Foundations: Design Choices and Trade-offs',
        'Advanced Query Foundations: Testing and Quality Checks',
        'Advanced Query Foundations: Real-World Use Case',
        'Advanced Query Foundations: Module Challenge and Review',
        'Complex Joins and Set Operations: Core Concepts and Vocabulary',
        'Complex Joins and Set Operations: How It Works Step by Step',
        'Complex Joins and Set Operations: Tools, Setup and Workflow',
        'Complex Joins and Set Operations: Worked Example',
        'Complex Joins and Set Operations: Guided Hands-On Practice',
        'Complex Joins and Set Operations: Common Mistakes and Debugging',
        'Complex Joins and Set Operations: Design Choices and Trade-offs',
        'Complex Joins and Set Operations: Testing and Quality Checks',
        'Complex Joins and Set Operations: Real-World Use Case',
        'Complex Joins and Set Operations: Module Challenge and Review',
        'Subqueries and CTEs: Core Concepts and Vocabulary',
        'Subqueries and CTEs: How It Works Step by Step',
        'Subqueries and CTEs: Tools, Setup and Workflow',
        'Subqueries and CTEs: Worked Example',
        'Subqueries and CTEs: Guided Hands-On Practice',
        'Subqueries and CTEs: Common Mistakes and Debugging',
        'Subqueries and CTEs: Design Choices and Trade-offs',
        'Subqueries and CTEs: Testing and Quality Checks',
        'Subqueries and CTEs: Real-World Use Case',
        'Subqueries and CTEs: Module Challenge and Review',
        'Window Functions and Analytics: Core Concepts and Vocabulary',
        'Window Functions and Analytics: How It Works Step by Step',
        'Window Functions and Analytics: Tools, Setup and Workflow',
        'Window Functions and Analytics: Worked Example',
        'Window Functions and Analytics: Guided Hands-On Practice',
        'Window Functions and Analytics: Common Mistakes and Debugging',
        'Window Functions and Analytics: Design Choices and Trade-offs',
        'Window Functions and Analytics: Testing and Quality Checks',
        'Window Functions and Analytics: Real-World Use Case',
        'Window Functions and Analytics: Module Challenge and Review',
        'Aggregation and Reporting: Core Concepts and Vocabulary',
        'Aggregation and Reporting: How It Works Step by Step',
        'Aggregation and Reporting: Tools, Setup and Workflow',
        'Aggregation and Reporting: Worked Example',
        'Aggregation and Reporting: Guided Hands-On Practice',
        'Aggregation and Reporting: Common Mistakes and Debugging',
        'Aggregation and Reporting: Design Choices and Trade-offs',
        'Aggregation and Reporting: Testing and Quality Checks',
        'Aggregation and Reporting: Real-World Use Case',
        'Aggregation and Reporting: Module Challenge and Review',
        'Indexes and Query Plans: Core Concepts and Vocabulary',
        'Indexes and Query Plans: How It Works Step by Step',
        'Indexes and Query Plans: Tools, Setup and Workflow',
        'Indexes and Query Plans: Worked Example',
        'Indexes and Query Plans: Guided Hands-On Practice',
        'Indexes and Query Plans: Common Mistakes and Debugging',
        'Indexes and Query Plans: Design Choices and Trade-offs',
        'Indexes and Query Plans: Testing and Quality Checks',
        'Indexes and Query Plans: Real-World Use Case',
        'Indexes and Query Plans: Module Challenge and Review',
        'Transactions and Concurrency: Core Concepts and Vocabulary',
        'Transactions and Concurrency: How It Works Step by Step',
        'Transactions and Concurrency: Tools, Setup and Workflow',
        'Transactions and Concurrency: Worked Example',
        'Transactions and Concurrency: Guided Hands-On Practice',
        'Transactions and Concurrency: Common Mistakes and Debugging',
        'Transactions and Concurrency: Design Choices and Trade-offs',
        'Transactions and Concurrency: Testing and Quality Checks',
        'Transactions and Concurrency: Real-World Use Case',
        'Transactions and Concurrency: Module Challenge and Review',
        'Constraints and Data Integrity: Core Concepts and Vocabulary',
        'Constraints and Data Integrity: How It Works Step by Step',
        'Constraints and Data Integrity: Tools, Setup and Workflow',
        'Constraints and Data Integrity: Worked Example',
        'Constraints and Data Integrity: Guided Hands-On Practice',
        'Constraints and Data Integrity: Common Mistakes and Debugging',
        'Constraints and Data Integrity: Design Choices and Trade-offs',
        'Constraints and Data Integrity: Testing and Quality Checks',
        'Constraints and Data Integrity: Real-World Use Case',
        'Constraints and Data Integrity: Module Challenge and Review',
        'Optimisation and Maintainability: Core Concepts and Vocabulary',
        'Optimisation and Maintainability: How It Works Step by Step',
        'Optimisation and Maintainability: Tools, Setup and Workflow',
        'Optimisation and Maintainability: Worked Example',
        'Optimisation and Maintainability: Guided Hands-On Practice',
        'Optimisation and Maintainability: Common Mistakes and Debugging',
        'Optimisation and Maintainability: Design Choices and Trade-offs',
        'Optimisation and Maintainability: Testing and Quality Checks',
        'Optimisation and Maintainability: Real-World Use Case',
        'Optimisation and Maintainability: Module Challenge and Review',
        'Advanced SQL Capstone: Core Concepts and Vocabulary',
        'Advanced SQL Capstone: How It Works Step by Step',
        'Advanced SQL Capstone: Tools, Setup and Workflow',
        'Advanced SQL Capstone: Worked Example',
        'Advanced SQL Capstone: Guided Hands-On Practice',
        'Advanced SQL Capstone: Common Mistakes and Debugging',
        'Advanced SQL Capstone: Design Choices and Trade-offs',
        'Advanced SQL Capstone: Testing and Quality Checks',
        'Advanced SQL Capstone: Real-World Use Case',
        'Advanced SQL Capstone: Module Challenge and Review',
    ]),
    'Database Administration': ('🗃️', [
        'Database Architecture and Operations: Core Concepts and Vocabulary',
        'Database Architecture and Operations: How It Works Step by Step',
        'Database Architecture and Operations: Tools, Setup and Workflow',
        'Database Architecture and Operations: Worked Example',
        'Database Architecture and Operations: Guided Hands-On Practice',
        'Database Architecture and Operations: Common Mistakes and Debugging',
        'Database Architecture and Operations: Design Choices and Trade-offs',
        'Database Architecture and Operations: Testing and Quality Checks',
        'Database Architecture and Operations: Real-World Use Case',
        'Database Architecture and Operations: Module Challenge and Review',
        'Installation and Configuration: Core Concepts and Vocabulary',
        'Installation and Configuration: How It Works Step by Step',
        'Installation and Configuration: Tools, Setup and Workflow',
        'Installation and Configuration: Worked Example',
        'Installation and Configuration: Guided Hands-On Practice',
        'Installation and Configuration: Common Mistakes and Debugging',
        'Installation and Configuration: Design Choices and Trade-offs',
        'Installation and Configuration: Testing and Quality Checks',
        'Installation and Configuration: Real-World Use Case',
        'Installation and Configuration: Module Challenge and Review',
        'Users, Roles and Privileges: Core Concepts and Vocabulary',
        'Users, Roles and Privileges: How It Works Step by Step',
        'Users, Roles and Privileges: Tools, Setup and Workflow',
        'Users, Roles and Privileges: Worked Example',
        'Users, Roles and Privileges: Guided Hands-On Practice',
        'Users, Roles and Privileges: Common Mistakes and Debugging',
        'Users, Roles and Privileges: Design Choices and Trade-offs',
        'Users, Roles and Privileges: Testing and Quality Checks',
        'Users, Roles and Privileges: Real-World Use Case',
        'Users, Roles and Privileges: Module Challenge and Review',
        'Backup and Recovery: Core Concepts and Vocabulary',
        'Backup and Recovery: How It Works Step by Step',
        'Backup and Recovery: Tools, Setup and Workflow',
        'Backup and Recovery: Worked Example',
        'Backup and Recovery: Guided Hands-On Practice',
        'Backup and Recovery: Common Mistakes and Debugging',
        'Backup and Recovery: Design Choices and Trade-offs',
        'Backup and Recovery: Testing and Quality Checks',
        'Backup and Recovery: Real-World Use Case',
        'Backup and Recovery: Module Challenge and Review',
        'Monitoring and Performance: Core Concepts and Vocabulary',
        'Monitoring and Performance: How It Works Step by Step',
        'Monitoring and Performance: Tools, Setup and Workflow',
        'Monitoring and Performance: Worked Example',
        'Monitoring and Performance: Guided Hands-On Practice',
        'Monitoring and Performance: Common Mistakes and Debugging',
        'Monitoring and Performance: Design Choices and Trade-offs',
        'Monitoring and Performance: Testing and Quality Checks',
        'Monitoring and Performance: Real-World Use Case',
        'Monitoring and Performance: Module Challenge and Review',
        'Indexes, Locks and Transactions: Core Concepts and Vocabulary',
        'Indexes, Locks and Transactions: How It Works Step by Step',
        'Indexes, Locks and Transactions: Tools, Setup and Workflow',
        'Indexes, Locks and Transactions: Worked Example',
        'Indexes, Locks and Transactions: Guided Hands-On Practice',
        'Indexes, Locks and Transactions: Common Mistakes and Debugging',
        'Indexes, Locks and Transactions: Design Choices and Trade-offs',
        'Indexes, Locks and Transactions: Testing and Quality Checks',
        'Indexes, Locks and Transactions: Real-World Use Case',
        'Indexes, Locks and Transactions: Module Challenge and Review',
        'Integrity and Maintenance: Core Concepts and Vocabulary',
        'Integrity and Maintenance: How It Works Step by Step',
        'Integrity and Maintenance: Tools, Setup and Workflow',
        'Integrity and Maintenance: Worked Example',
        'Integrity and Maintenance: Guided Hands-On Practice',
        'Integrity and Maintenance: Common Mistakes and Debugging',
        'Integrity and Maintenance: Design Choices and Trade-offs',
        'Integrity and Maintenance: Testing and Quality Checks',
        'Integrity and Maintenance: Real-World Use Case',
        'Integrity and Maintenance: Module Challenge and Review',
        'Migrations and Change Control: Core Concepts and Vocabulary',
        'Migrations and Change Control: How It Works Step by Step',
        'Migrations and Change Control: Tools, Setup and Workflow',
        'Migrations and Change Control: Worked Example',
        'Migrations and Change Control: Guided Hands-On Practice',
        'Migrations and Change Control: Common Mistakes and Debugging',
        'Migrations and Change Control: Design Choices and Trade-offs',
        'Migrations and Change Control: Testing and Quality Checks',
        'Migrations and Change Control: Real-World Use Case',
        'Migrations and Change Control: Module Challenge and Review',
        'Auditing and Incident Response: Core Concepts and Vocabulary',
        'Auditing and Incident Response: How It Works Step by Step',
        'Auditing and Incident Response: Tools, Setup and Workflow',
        'Auditing and Incident Response: Worked Example',
        'Auditing and Incident Response: Guided Hands-On Practice',
        'Auditing and Incident Response: Common Mistakes and Debugging',
        'Auditing and Incident Response: Design Choices and Trade-offs',
        'Auditing and Incident Response: Testing and Quality Checks',
        'Auditing and Incident Response: Real-World Use Case',
        'Auditing and Incident Response: Module Challenge and Review',
        'Database Administration Capstone: Core Concepts and Vocabulary',
        'Database Administration Capstone: How It Works Step by Step',
        'Database Administration Capstone: Tools, Setup and Workflow',
        'Database Administration Capstone: Worked Example',
        'Database Administration Capstone: Guided Hands-On Practice',
        'Database Administration Capstone: Common Mistakes and Debugging',
        'Database Administration Capstone: Design Choices and Trade-offs',
        'Database Administration Capstone: Testing and Quality Checks',
        'Database Administration Capstone: Real-World Use Case',
        'Database Administration Capstone: Module Challenge and Review',
    ]),
    'Data Visualisation': ('📈', [
        'Visualisation Goals and Audiences: Core Concepts and Vocabulary',
        'Visualisation Goals and Audiences: How It Works Step by Step',
        'Visualisation Goals and Audiences: Tools, Setup and Workflow',
        'Visualisation Goals and Audiences: Worked Example',
        'Visualisation Goals and Audiences: Guided Hands-On Practice',
        'Visualisation Goals and Audiences: Common Mistakes and Debugging',
        'Visualisation Goals and Audiences: Design Choices and Trade-offs',
        'Visualisation Goals and Audiences: Testing and Quality Checks',
        'Visualisation Goals and Audiences: Real-World Use Case',
        'Visualisation Goals and Audiences: Module Challenge and Review',
        'Data Types and Visual Encodings: Core Concepts and Vocabulary',
        'Data Types and Visual Encodings: How It Works Step by Step',
        'Data Types and Visual Encodings: Tools, Setup and Workflow',
        'Data Types and Visual Encodings: Worked Example',
        'Data Types and Visual Encodings: Guided Hands-On Practice',
        'Data Types and Visual Encodings: Common Mistakes and Debugging',
        'Data Types and Visual Encodings: Design Choices and Trade-offs',
        'Data Types and Visual Encodings: Testing and Quality Checks',
        'Data Types and Visual Encodings: Real-World Use Case',
        'Data Types and Visual Encodings: Module Challenge and Review',
        'Chart Selection: Core Concepts and Vocabulary',
        'Chart Selection: How It Works Step by Step',
        'Chart Selection: Tools, Setup and Workflow',
        'Chart Selection: Worked Example',
        'Chart Selection: Guided Hands-On Practice',
        'Chart Selection: Common Mistakes and Debugging',
        'Chart Selection: Design Choices and Trade-offs',
        'Chart Selection: Testing and Quality Checks',
        'Chart Selection: Real-World Use Case',
        'Chart Selection: Module Challenge and Review',
        'Scales, Axes and Comparisons: Core Concepts and Vocabulary',
        'Scales, Axes and Comparisons: How It Works Step by Step',
        'Scales, Axes and Comparisons: Tools, Setup and Workflow',
        'Scales, Axes and Comparisons: Worked Example',
        'Scales, Axes and Comparisons: Guided Hands-On Practice',
        'Scales, Axes and Comparisons: Common Mistakes and Debugging',
        'Scales, Axes and Comparisons: Design Choices and Trade-offs',
        'Scales, Axes and Comparisons: Testing and Quality Checks',
        'Scales, Axes and Comparisons: Real-World Use Case',
        'Scales, Axes and Comparisons: Module Challenge and Review',
        'Distributions and Uncertainty: Core Concepts and Vocabulary',
        'Distributions and Uncertainty: How It Works Step by Step',
        'Distributions and Uncertainty: Tools, Setup and Workflow',
        'Distributions and Uncertainty: Worked Example',
        'Distributions and Uncertainty: Guided Hands-On Practice',
        'Distributions and Uncertainty: Common Mistakes and Debugging',
        'Distributions and Uncertainty: Design Choices and Trade-offs',
        'Distributions and Uncertainty: Testing and Quality Checks',
        'Distributions and Uncertainty: Real-World Use Case',
        'Distributions and Uncertainty: Module Challenge and Review',
        'Relationships and Multivariable Data: Core Concepts and Vocabulary',
        'Relationships and Multivariable Data: How It Works Step by Step',
        'Relationships and Multivariable Data: Tools, Setup and Workflow',
        'Relationships and Multivariable Data: Worked Example',
        'Relationships and Multivariable Data: Guided Hands-On Practice',
        'Relationships and Multivariable Data: Common Mistakes and Debugging',
        'Relationships and Multivariable Data: Design Choices and Trade-offs',
        'Relationships and Multivariable Data: Testing and Quality Checks',
        'Relationships and Multivariable Data: Real-World Use Case',
        'Relationships and Multivariable Data: Module Challenge and Review',
        'Colour, Labels and Accessibility: Core Concepts and Vocabulary',
        'Colour, Labels and Accessibility: How It Works Step by Step',
        'Colour, Labels and Accessibility: Tools, Setup and Workflow',
        'Colour, Labels and Accessibility: Worked Example',
        'Colour, Labels and Accessibility: Guided Hands-On Practice',
        'Colour, Labels and Accessibility: Common Mistakes and Debugging',
        'Colour, Labels and Accessibility: Design Choices and Trade-offs',
        'Colour, Labels and Accessibility: Testing and Quality Checks',
        'Colour, Labels and Accessibility: Real-World Use Case',
        'Colour, Labels and Accessibility: Module Challenge and Review',
        'Dashboards and Interaction: Core Concepts and Vocabulary',
        'Dashboards and Interaction: How It Works Step by Step',
        'Dashboards and Interaction: Tools, Setup and Workflow',
        'Dashboards and Interaction: Worked Example',
        'Dashboards and Interaction: Guided Hands-On Practice',
        'Dashboards and Interaction: Common Mistakes and Debugging',
        'Dashboards and Interaction: Design Choices and Trade-offs',
        'Dashboards and Interaction: Testing and Quality Checks',
        'Dashboards and Interaction: Real-World Use Case',
        'Dashboards and Interaction: Module Challenge and Review',
        'Misleading Charts and Ethics: Core Concepts and Vocabulary',
        'Misleading Charts and Ethics: How It Works Step by Step',
        'Misleading Charts and Ethics: Tools, Setup and Workflow',
        'Misleading Charts and Ethics: Worked Example',
        'Misleading Charts and Ethics: Guided Hands-On Practice',
        'Misleading Charts and Ethics: Common Mistakes and Debugging',
        'Misleading Charts and Ethics: Design Choices and Trade-offs',
        'Misleading Charts and Ethics: Testing and Quality Checks',
        'Misleading Charts and Ethics: Real-World Use Case',
        'Misleading Charts and Ethics: Module Challenge and Review',
        'Data Storytelling Capstone: Core Concepts and Vocabulary',
        'Data Storytelling Capstone: How It Works Step by Step',
        'Data Storytelling Capstone: Tools, Setup and Workflow',
        'Data Storytelling Capstone: Worked Example',
        'Data Storytelling Capstone: Guided Hands-On Practice',
        'Data Storytelling Capstone: Common Mistakes and Debugging',
        'Data Storytelling Capstone: Design Choices and Trade-offs',
        'Data Storytelling Capstone: Testing and Quality Checks',
        'Data Storytelling Capstone: Real-World Use Case',
        'Data Storytelling Capstone: Module Challenge and Review',
    ]),
    'Figma and Prototyping': ('🖌️', [
        'Figma Workspace and Files: Core Concepts and Vocabulary',
        'Figma Workspace and Files: How It Works Step by Step',
        'Figma Workspace and Files: Tools, Setup and Workflow',
        'Figma Workspace and Files: Worked Example',
        'Figma Workspace and Files: Guided Hands-On Practice',
        'Figma Workspace and Files: Common Mistakes and Debugging',
        'Figma Workspace and Files: Design Choices and Trade-offs',
        'Figma Workspace and Files: Testing and Quality Checks',
        'Figma Workspace and Files: Real-World Use Case',
        'Figma Workspace and Files: Module Challenge and Review',
        'Frames, Grids and Layout: Core Concepts and Vocabulary',
        'Frames, Grids and Layout: How It Works Step by Step',
        'Frames, Grids and Layout: Tools, Setup and Workflow',
        'Frames, Grids and Layout: Worked Example',
        'Frames, Grids and Layout: Guided Hands-On Practice',
        'Frames, Grids and Layout: Common Mistakes and Debugging',
        'Frames, Grids and Layout: Design Choices and Trade-offs',
        'Frames, Grids and Layout: Testing and Quality Checks',
        'Frames, Grids and Layout: Real-World Use Case',
        'Frames, Grids and Layout: Module Challenge and Review',
        'Typography and Colour Systems: Core Concepts and Vocabulary',
        'Typography and Colour Systems: How It Works Step by Step',
        'Typography and Colour Systems: Tools, Setup and Workflow',
        'Typography and Colour Systems: Worked Example',
        'Typography and Colour Systems: Guided Hands-On Practice',
        'Typography and Colour Systems: Common Mistakes and Debugging',
        'Typography and Colour Systems: Design Choices and Trade-offs',
        'Typography and Colour Systems: Testing and Quality Checks',
        'Typography and Colour Systems: Real-World Use Case',
        'Typography and Colour Systems: Module Challenge and Review',
        'Components and Variants: Core Concepts and Vocabulary',
        'Components and Variants: How It Works Step by Step',
        'Components and Variants: Tools, Setup and Workflow',
        'Components and Variants: Worked Example',
        'Components and Variants: Guided Hands-On Practice',
        'Components and Variants: Common Mistakes and Debugging',
        'Components and Variants: Design Choices and Trade-offs',
        'Components and Variants: Testing and Quality Checks',
        'Components and Variants: Real-World Use Case',
        'Components and Variants: Module Challenge and Review',
        'Auto Layout and Constraints: Core Concepts and Vocabulary',
        'Auto Layout and Constraints: How It Works Step by Step',
        'Auto Layout and Constraints: Tools, Setup and Workflow',
        'Auto Layout and Constraints: Worked Example',
        'Auto Layout and Constraints: Guided Hands-On Practice',
        'Auto Layout and Constraints: Common Mistakes and Debugging',
        'Auto Layout and Constraints: Design Choices and Trade-offs',
        'Auto Layout and Constraints: Testing and Quality Checks',
        'Auto Layout and Constraints: Real-World Use Case',
        'Auto Layout and Constraints: Module Challenge and Review',
        'Wireframes and User Flows: Core Concepts and Vocabulary',
        'Wireframes and User Flows: How It Works Step by Step',
        'Wireframes and User Flows: Tools, Setup and Workflow',
        'Wireframes and User Flows: Worked Example',
        'Wireframes and User Flows: Guided Hands-On Practice',
        'Wireframes and User Flows: Common Mistakes and Debugging',
        'Wireframes and User Flows: Design Choices and Trade-offs',
        'Wireframes and User Flows: Testing and Quality Checks',
        'Wireframes and User Flows: Real-World Use Case',
        'Wireframes and User Flows: Module Challenge and Review',
        'Interactive Prototyping: Core Concepts and Vocabulary',
        'Interactive Prototyping: How It Works Step by Step',
        'Interactive Prototyping: Tools, Setup and Workflow',
        'Interactive Prototyping: Worked Example',
        'Interactive Prototyping: Guided Hands-On Practice',
        'Interactive Prototyping: Common Mistakes and Debugging',
        'Interactive Prototyping: Design Choices and Trade-offs',
        'Interactive Prototyping: Testing and Quality Checks',
        'Interactive Prototyping: Real-World Use Case',
        'Interactive Prototyping: Module Challenge and Review',
        'Responsive and Adaptive Design: Core Concepts and Vocabulary',
        'Responsive and Adaptive Design: How It Works Step by Step',
        'Responsive and Adaptive Design: Tools, Setup and Workflow',
        'Responsive and Adaptive Design: Worked Example',
        'Responsive and Adaptive Design: Guided Hands-On Practice',
        'Responsive and Adaptive Design: Common Mistakes and Debugging',
        'Responsive and Adaptive Design: Design Choices and Trade-offs',
        'Responsive and Adaptive Design: Testing and Quality Checks',
        'Responsive and Adaptive Design: Real-World Use Case',
        'Responsive and Adaptive Design: Module Challenge and Review',
        'Usability Testing and Handoff: Core Concepts and Vocabulary',
        'Usability Testing and Handoff: How It Works Step by Step',
        'Usability Testing and Handoff: Tools, Setup and Workflow',
        'Usability Testing and Handoff: Worked Example',
        'Usability Testing and Handoff: Guided Hands-On Practice',
        'Usability Testing and Handoff: Common Mistakes and Debugging',
        'Usability Testing and Handoff: Design Choices and Trade-offs',
        'Usability Testing and Handoff: Testing and Quality Checks',
        'Usability Testing and Handoff: Real-World Use Case',
        'Usability Testing and Handoff: Module Challenge and Review',
        'Figma Product Prototype Capstone: Core Concepts and Vocabulary',
        'Figma Product Prototype Capstone: How It Works Step by Step',
        'Figma Product Prototype Capstone: Tools, Setup and Workflow',
        'Figma Product Prototype Capstone: Worked Example',
        'Figma Product Prototype Capstone: Guided Hands-On Practice',
        'Figma Product Prototype Capstone: Common Mistakes and Debugging',
        'Figma Product Prototype Capstone: Design Choices and Trade-offs',
        'Figma Product Prototype Capstone: Testing and Quality Checks',
        'Figma Product Prototype Capstone: Real-World Use Case',
        'Figma Product Prototype Capstone: Module Challenge and Review',
    ]),
    'Graphic Design Fundamentals': ('🎨', [
        'Design Briefs and Audience: Core Concepts and Vocabulary',
        'Design Briefs and Audience: How It Works Step by Step',
        'Design Briefs and Audience: Tools, Setup and Workflow',
        'Design Briefs and Audience: Worked Example',
        'Design Briefs and Audience: Guided Hands-On Practice',
        'Design Briefs and Audience: Common Mistakes and Debugging',
        'Design Briefs and Audience: Design Choices and Trade-offs',
        'Design Briefs and Audience: Testing and Quality Checks',
        'Design Briefs and Audience: Real-World Use Case',
        'Design Briefs and Audience: Module Challenge and Review',
        'Visual Principles and Composition: Core Concepts and Vocabulary',
        'Visual Principles and Composition: How It Works Step by Step',
        'Visual Principles and Composition: Tools, Setup and Workflow',
        'Visual Principles and Composition: Worked Example',
        'Visual Principles and Composition: Guided Hands-On Practice',
        'Visual Principles and Composition: Common Mistakes and Debugging',
        'Visual Principles and Composition: Design Choices and Trade-offs',
        'Visual Principles and Composition: Testing and Quality Checks',
        'Visual Principles and Composition: Real-World Use Case',
        'Visual Principles and Composition: Module Challenge and Review',
        'Typography Systems: Core Concepts and Vocabulary',
        'Typography Systems: How It Works Step by Step',
        'Typography Systems: Tools, Setup and Workflow',
        'Typography Systems: Worked Example',
        'Typography Systems: Guided Hands-On Practice',
        'Typography Systems: Common Mistakes and Debugging',
        'Typography Systems: Design Choices and Trade-offs',
        'Typography Systems: Testing and Quality Checks',
        'Typography Systems: Real-World Use Case',
        'Typography Systems: Module Challenge and Review',
        'Colour Theory and Contrast: Core Concepts and Vocabulary',
        'Colour Theory and Contrast: How It Works Step by Step',
        'Colour Theory and Contrast: Tools, Setup and Workflow',
        'Colour Theory and Contrast: Worked Example',
        'Colour Theory and Contrast: Guided Hands-On Practice',
        'Colour Theory and Contrast: Common Mistakes and Debugging',
        'Colour Theory and Contrast: Design Choices and Trade-offs',
        'Colour Theory and Contrast: Testing and Quality Checks',
        'Colour Theory and Contrast: Real-World Use Case',
        'Colour Theory and Contrast: Module Challenge and Review',
        'Grid, Alignment and Spacing: Core Concepts and Vocabulary',
        'Grid, Alignment and Spacing: How It Works Step by Step',
        'Grid, Alignment and Spacing: Tools, Setup and Workflow',
        'Grid, Alignment and Spacing: Worked Example',
        'Grid, Alignment and Spacing: Guided Hands-On Practice',
        'Grid, Alignment and Spacing: Common Mistakes and Debugging',
        'Grid, Alignment and Spacing: Design Choices and Trade-offs',
        'Grid, Alignment and Spacing: Testing and Quality Checks',
        'Grid, Alignment and Spacing: Real-World Use Case',
        'Grid, Alignment and Spacing: Module Challenge and Review',
        'Images, Formats and Resolution: Core Concepts and Vocabulary',
        'Images, Formats and Resolution: How It Works Step by Step',
        'Images, Formats and Resolution: Tools, Setup and Workflow',
        'Images, Formats and Resolution: Worked Example',
        'Images, Formats and Resolution: Guided Hands-On Practice',
        'Images, Formats and Resolution: Common Mistakes and Debugging',
        'Images, Formats and Resolution: Design Choices and Trade-offs',
        'Images, Formats and Resolution: Testing and Quality Checks',
        'Images, Formats and Resolution: Real-World Use Case',
        'Images, Formats and Resolution: Module Challenge and Review',
        'Brand Identity and Consistency: Core Concepts and Vocabulary',
        'Brand Identity and Consistency: How It Works Step by Step',
        'Brand Identity and Consistency: Tools, Setup and Workflow',
        'Brand Identity and Consistency: Worked Example',
        'Brand Identity and Consistency: Guided Hands-On Practice',
        'Brand Identity and Consistency: Common Mistakes and Debugging',
        'Brand Identity and Consistency: Design Choices and Trade-offs',
        'Brand Identity and Consistency: Testing and Quality Checks',
        'Brand Identity and Consistency: Real-World Use Case',
        'Brand Identity and Consistency: Module Challenge and Review',
        'Digital and Print Production: Core Concepts and Vocabulary',
        'Digital and Print Production: How It Works Step by Step',
        'Digital and Print Production: Tools, Setup and Workflow',
        'Digital and Print Production: Worked Example',
        'Digital and Print Production: Guided Hands-On Practice',
        'Digital and Print Production: Common Mistakes and Debugging',
        'Digital and Print Production: Design Choices and Trade-offs',
        'Digital and Print Production: Testing and Quality Checks',
        'Digital and Print Production: Real-World Use Case',
        'Digital and Print Production: Module Challenge and Review',
        'Accessibility and Design Critique: Core Concepts and Vocabulary',
        'Accessibility and Design Critique: How It Works Step by Step',
        'Accessibility and Design Critique: Tools, Setup and Workflow',
        'Accessibility and Design Critique: Worked Example',
        'Accessibility and Design Critique: Guided Hands-On Practice',
        'Accessibility and Design Critique: Common Mistakes and Debugging',
        'Accessibility and Design Critique: Design Choices and Trade-offs',
        'Accessibility and Design Critique: Testing and Quality Checks',
        'Accessibility and Design Critique: Real-World Use Case',
        'Accessibility and Design Critique: Module Challenge and Review',
        'Graphic Design Portfolio Capstone: Core Concepts and Vocabulary',
        'Graphic Design Portfolio Capstone: How It Works Step by Step',
        'Graphic Design Portfolio Capstone: Tools, Setup and Workflow',
        'Graphic Design Portfolio Capstone: Worked Example',
        'Graphic Design Portfolio Capstone: Guided Hands-On Practice',
        'Graphic Design Portfolio Capstone: Common Mistakes and Debugging',
        'Graphic Design Portfolio Capstone: Design Choices and Trade-offs',
        'Graphic Design Portfolio Capstone: Testing and Quality Checks',
        'Graphic Design Portfolio Capstone: Real-World Use Case',
        'Graphic Design Portfolio Capstone: Module Challenge and Review',
    ]),
    'Game Development Fundamentals': ('🎮', [
        'Game Design and Core Loops: Core Concepts and Vocabulary',
        'Game Design and Core Loops: How It Works Step by Step',
        'Game Design and Core Loops: Tools, Setup and Workflow',
        'Game Design and Core Loops: Worked Example',
        'Game Design and Core Loops: Guided Hands-On Practice',
        'Game Design and Core Loops: Common Mistakes and Debugging',
        'Game Design and Core Loops: Design Choices and Trade-offs',
        'Game Design and Core Loops: Testing and Quality Checks',
        'Game Design and Core Loops: Real-World Use Case',
        'Game Design and Core Loops: Module Challenge and Review',
        'Engine Setup and Project Structure: Core Concepts and Vocabulary',
        'Engine Setup and Project Structure: How It Works Step by Step',
        'Engine Setup and Project Structure: Tools, Setup and Workflow',
        'Engine Setup and Project Structure: Worked Example',
        'Engine Setup and Project Structure: Guided Hands-On Practice',
        'Engine Setup and Project Structure: Common Mistakes and Debugging',
        'Engine Setup and Project Structure: Design Choices and Trade-offs',
        'Engine Setup and Project Structure: Testing and Quality Checks',
        'Engine Setup and Project Structure: Real-World Use Case',
        'Engine Setup and Project Structure: Module Challenge and Review',
        'Input and Player Movement: Core Concepts and Vocabulary',
        'Input and Player Movement: How It Works Step by Step',
        'Input and Player Movement: Tools, Setup and Workflow',
        'Input and Player Movement: Worked Example',
        'Input and Player Movement: Guided Hands-On Practice',
        'Input and Player Movement: Common Mistakes and Debugging',
        'Input and Player Movement: Design Choices and Trade-offs',
        'Input and Player Movement: Testing and Quality Checks',
        'Input and Player Movement: Real-World Use Case',
        'Input and Player Movement: Module Challenge and Review',
        'Coordinates, Physics and Collisions: Core Concepts and Vocabulary',
        'Coordinates, Physics and Collisions: How It Works Step by Step',
        'Coordinates, Physics and Collisions: Tools, Setup and Workflow',
        'Coordinates, Physics and Collisions: Worked Example',
        'Coordinates, Physics and Collisions: Guided Hands-On Practice',
        'Coordinates, Physics and Collisions: Common Mistakes and Debugging',
        'Coordinates, Physics and Collisions: Design Choices and Trade-offs',
        'Coordinates, Physics and Collisions: Testing and Quality Checks',
        'Coordinates, Physics and Collisions: Real-World Use Case',
        'Coordinates, Physics and Collisions: Module Challenge and Review',
        'Game States and Scene Flow: Core Concepts and Vocabulary',
        'Game States and Scene Flow: How It Works Step by Step',
        'Game States and Scene Flow: Tools, Setup and Workflow',
        'Game States and Scene Flow: Worked Example',
        'Game States and Scene Flow: Guided Hands-On Practice',
        'Game States and Scene Flow: Common Mistakes and Debugging',
        'Game States and Scene Flow: Design Choices and Trade-offs',
        'Game States and Scene Flow: Testing and Quality Checks',
        'Game States and Scene Flow: Real-World Use Case',
        'Game States and Scene Flow: Module Challenge and Review',
        'Scoring, Health and Progression: Core Concepts and Vocabulary',
        'Scoring, Health and Progression: How It Works Step by Step',
        'Scoring, Health and Progression: Tools, Setup and Workflow',
        'Scoring, Health and Progression: Worked Example',
        'Scoring, Health and Progression: Guided Hands-On Practice',
        'Scoring, Health and Progression: Common Mistakes and Debugging',
        'Scoring, Health and Progression: Design Choices and Trade-offs',
        'Scoring, Health and Progression: Testing and Quality Checks',
        'Scoring, Health and Progression: Real-World Use Case',
        'Scoring, Health and Progression: Module Challenge and Review',
        'Level Design and Difficulty: Core Concepts and Vocabulary',
        'Level Design and Difficulty: How It Works Step by Step',
        'Level Design and Difficulty: Tools, Setup and Workflow',
        'Level Design and Difficulty: Worked Example',
        'Level Design and Difficulty: Guided Hands-On Practice',
        'Level Design and Difficulty: Common Mistakes and Debugging',
        'Level Design and Difficulty: Design Choices and Trade-offs',
        'Level Design and Difficulty: Testing and Quality Checks',
        'Level Design and Difficulty: Real-World Use Case',
        'Level Design and Difficulty: Module Challenge and Review',
        'Audio, Animation and Feedback: Core Concepts and Vocabulary',
        'Audio, Animation and Feedback: How It Works Step by Step',
        'Audio, Animation and Feedback: Tools, Setup and Workflow',
        'Audio, Animation and Feedback: Worked Example',
        'Audio, Animation and Feedback: Guided Hands-On Practice',
        'Audio, Animation and Feedback: Common Mistakes and Debugging',
        'Audio, Animation and Feedback: Design Choices and Trade-offs',
        'Audio, Animation and Feedback: Testing and Quality Checks',
        'Audio, Animation and Feedback: Real-World Use Case',
        'Audio, Animation and Feedback: Module Challenge and Review',
        'Testing, Optimisation and Publishing: Core Concepts and Vocabulary',
        'Testing, Optimisation and Publishing: How It Works Step by Step',
        'Testing, Optimisation and Publishing: Tools, Setup and Workflow',
        'Testing, Optimisation and Publishing: Worked Example',
        'Testing, Optimisation and Publishing: Guided Hands-On Practice',
        'Testing, Optimisation and Publishing: Common Mistakes and Debugging',
        'Testing, Optimisation and Publishing: Design Choices and Trade-offs',
        'Testing, Optimisation and Publishing: Testing and Quality Checks',
        'Testing, Optimisation and Publishing: Real-World Use Case',
        'Testing, Optimisation and Publishing: Module Challenge and Review',
        'Game Development Capstone: Core Concepts and Vocabulary',
        'Game Development Capstone: How It Works Step by Step',
        'Game Development Capstone: Tools, Setup and Workflow',
        'Game Development Capstone: Worked Example',
        'Game Development Capstone: Guided Hands-On Practice',
        'Game Development Capstone: Common Mistakes and Debugging',
        'Game Development Capstone: Design Choices and Trade-offs',
        'Game Development Capstone: Testing and Quality Checks',
        'Game Development Capstone: Real-World Use Case',
        'Game Development Capstone: Module Challenge and Review',
    ]),
    'Technical Interview Preparation': ('🎯', [
        'Interview Planning and Role Analysis: Core Concepts and Vocabulary',
        'Interview Planning and Role Analysis: How It Works Step by Step',
        'Interview Planning and Role Analysis: Tools, Setup and Workflow',
        'Interview Planning and Role Analysis: Worked Example',
        'Interview Planning and Role Analysis: Guided Hands-On Practice',
        'Interview Planning and Role Analysis: Common Mistakes and Debugging',
        'Interview Planning and Role Analysis: Design Choices and Trade-offs',
        'Interview Planning and Role Analysis: Testing and Quality Checks',
        'Interview Planning and Role Analysis: Real-World Use Case',
        'Interview Planning and Role Analysis: Module Challenge and Review',
        'Core Computer Science Review: Core Concepts and Vocabulary',
        'Core Computer Science Review: How It Works Step by Step',
        'Core Computer Science Review: Tools, Setup and Workflow',
        'Core Computer Science Review: Worked Example',
        'Core Computer Science Review: Guided Hands-On Practice',
        'Core Computer Science Review: Common Mistakes and Debugging',
        'Core Computer Science Review: Design Choices and Trade-offs',
        'Core Computer Science Review: Testing and Quality Checks',
        'Core Computer Science Review: Real-World Use Case',
        'Core Computer Science Review: Module Challenge and Review',
        'Data Structures and Complexity: Core Concepts and Vocabulary',
        'Data Structures and Complexity: How It Works Step by Step',
        'Data Structures and Complexity: Tools, Setup and Workflow',
        'Data Structures and Complexity: Worked Example',
        'Data Structures and Complexity: Guided Hands-On Practice',
        'Data Structures and Complexity: Common Mistakes and Debugging',
        'Data Structures and Complexity: Design Choices and Trade-offs',
        'Data Structures and Complexity: Testing and Quality Checks',
        'Data Structures and Complexity: Real-World Use Case',
        'Data Structures and Complexity: Module Challenge and Review',
        'Algorithmic Problem Solving: Core Concepts and Vocabulary',
        'Algorithmic Problem Solving: How It Works Step by Step',
        'Algorithmic Problem Solving: Tools, Setup and Workflow',
        'Algorithmic Problem Solving: Worked Example',
        'Algorithmic Problem Solving: Guided Hands-On Practice',
        'Algorithmic Problem Solving: Common Mistakes and Debugging',
        'Algorithmic Problem Solving: Design Choices and Trade-offs',
        'Algorithmic Problem Solving: Testing and Quality Checks',
        'Algorithmic Problem Solving: Real-World Use Case',
        'Algorithmic Problem Solving: Module Challenge and Review',
        'Coding Under Time Constraints: Core Concepts and Vocabulary',
        'Coding Under Time Constraints: How It Works Step by Step',
        'Coding Under Time Constraints: Tools, Setup and Workflow',
        'Coding Under Time Constraints: Worked Example',
        'Coding Under Time Constraints: Guided Hands-On Practice',
        'Coding Under Time Constraints: Common Mistakes and Debugging',
        'Coding Under Time Constraints: Design Choices and Trade-offs',
        'Coding Under Time Constraints: Testing and Quality Checks',
        'Coding Under Time Constraints: Real-World Use Case',
        'Coding Under Time Constraints: Module Challenge and Review',
        'Debugging and Testing Solutions: Core Concepts and Vocabulary',
        'Debugging and Testing Solutions: How It Works Step by Step',
        'Debugging and Testing Solutions: Tools, Setup and Workflow',
        'Debugging and Testing Solutions: Worked Example',
        'Debugging and Testing Solutions: Guided Hands-On Practice',
        'Debugging and Testing Solutions: Common Mistakes and Debugging',
        'Debugging and Testing Solutions: Design Choices and Trade-offs',
        'Debugging and Testing Solutions: Testing and Quality Checks',
        'Debugging and Testing Solutions: Real-World Use Case',
        'Debugging and Testing Solutions: Module Challenge and Review',
        'SQL and Data Questions: Core Concepts and Vocabulary',
        'SQL and Data Questions: How It Works Step by Step',
        'SQL and Data Questions: Tools, Setup and Workflow',
        'SQL and Data Questions: Worked Example',
        'SQL and Data Questions: Guided Hands-On Practice',
        'SQL and Data Questions: Common Mistakes and Debugging',
        'SQL and Data Questions: Design Choices and Trade-offs',
        'SQL and Data Questions: Testing and Quality Checks',
        'SQL and Data Questions: Real-World Use Case',
        'SQL and Data Questions: Module Challenge and Review',
        'System Design Interview Basics: Core Concepts and Vocabulary',
        'System Design Interview Basics: How It Works Step by Step',
        'System Design Interview Basics: Tools, Setup and Workflow',
        'System Design Interview Basics: Worked Example',
        'System Design Interview Basics: Guided Hands-On Practice',
        'System Design Interview Basics: Common Mistakes and Debugging',
        'System Design Interview Basics: Design Choices and Trade-offs',
        'System Design Interview Basics: Testing and Quality Checks',
        'System Design Interview Basics: Real-World Use Case',
        'System Design Interview Basics: Module Challenge and Review',
        'Communication and Behavioural Stories: Core Concepts and Vocabulary',
        'Communication and Behavioural Stories: How It Works Step by Step',
        'Communication and Behavioural Stories: Tools, Setup and Workflow',
        'Communication and Behavioural Stories: Worked Example',
        'Communication and Behavioural Stories: Guided Hands-On Practice',
        'Communication and Behavioural Stories: Common Mistakes and Debugging',
        'Communication and Behavioural Stories: Design Choices and Trade-offs',
        'Communication and Behavioural Stories: Testing and Quality Checks',
        'Communication and Behavioural Stories: Real-World Use Case',
        'Communication and Behavioural Stories: Module Challenge and Review',
        'Mock Interview Capstone: Core Concepts and Vocabulary',
        'Mock Interview Capstone: How It Works Step by Step',
        'Mock Interview Capstone: Tools, Setup and Workflow',
        'Mock Interview Capstone: Worked Example',
        'Mock Interview Capstone: Guided Hands-On Practice',
        'Mock Interview Capstone: Common Mistakes and Debugging',
        'Mock Interview Capstone: Design Choices and Trade-offs',
        'Mock Interview Capstone: Testing and Quality Checks',
        'Mock Interview Capstone: Real-World Use Case',
        'Mock Interview Capstone: Module Challenge and Review',
    ]),
    'Resume & Portfolio Building': ('📄', [
        'Career Goals and Positioning: Core Concepts and Vocabulary',
        'Career Goals and Positioning: How It Works Step by Step',
        'Career Goals and Positioning: Tools, Setup and Workflow',
        'Career Goals and Positioning: Worked Example',
        'Career Goals and Positioning: Guided Hands-On Practice',
        'Career Goals and Positioning: Common Mistakes and Debugging',
        'Career Goals and Positioning: Design Choices and Trade-offs',
        'Career Goals and Positioning: Testing and Quality Checks',
        'Career Goals and Positioning: Real-World Use Case',
        'Career Goals and Positioning: Module Challenge and Review',
        'Resume Structure and Evidence: Core Concepts and Vocabulary',
        'Resume Structure and Evidence: How It Works Step by Step',
        'Resume Structure and Evidence: Tools, Setup and Workflow',
        'Resume Structure and Evidence: Worked Example',
        'Resume Structure and Evidence: Guided Hands-On Practice',
        'Resume Structure and Evidence: Common Mistakes and Debugging',
        'Resume Structure and Evidence: Design Choices and Trade-offs',
        'Resume Structure and Evidence: Testing and Quality Checks',
        'Resume Structure and Evidence: Real-World Use Case',
        'Resume Structure and Evidence: Module Challenge and Review',
        'Writing Impactful Project Bullets: Core Concepts and Vocabulary',
        'Writing Impactful Project Bullets: How It Works Step by Step',
        'Writing Impactful Project Bullets: Tools, Setup and Workflow',
        'Writing Impactful Project Bullets: Worked Example',
        'Writing Impactful Project Bullets: Guided Hands-On Practice',
        'Writing Impactful Project Bullets: Common Mistakes and Debugging',
        'Writing Impactful Project Bullets: Design Choices and Trade-offs',
        'Writing Impactful Project Bullets: Testing and Quality Checks',
        'Writing Impactful Project Bullets: Real-World Use Case',
        'Writing Impactful Project Bullets: Module Challenge and Review',
        'Skills and Experience Presentation: Core Concepts and Vocabulary',
        'Skills and Experience Presentation: How It Works Step by Step',
        'Skills and Experience Presentation: Tools, Setup and Workflow',
        'Skills and Experience Presentation: Worked Example',
        'Skills and Experience Presentation: Guided Hands-On Practice',
        'Skills and Experience Presentation: Common Mistakes and Debugging',
        'Skills and Experience Presentation: Design Choices and Trade-offs',
        'Skills and Experience Presentation: Testing and Quality Checks',
        'Skills and Experience Presentation: Real-World Use Case',
        'Skills and Experience Presentation: Module Challenge and Review',
        'Portfolio Information Architecture: Core Concepts and Vocabulary',
        'Portfolio Information Architecture: How It Works Step by Step',
        'Portfolio Information Architecture: Tools, Setup and Workflow',
        'Portfolio Information Architecture: Worked Example',
        'Portfolio Information Architecture: Guided Hands-On Practice',
        'Portfolio Information Architecture: Common Mistakes and Debugging',
        'Portfolio Information Architecture: Design Choices and Trade-offs',
        'Portfolio Information Architecture: Testing and Quality Checks',
        'Portfolio Information Architecture: Real-World Use Case',
        'Portfolio Information Architecture: Module Challenge and Review',
        'Project Case Studies: Core Concepts and Vocabulary',
        'Project Case Studies: How It Works Step by Step',
        'Project Case Studies: Tools, Setup and Workflow',
        'Project Case Studies: Worked Example',
        'Project Case Studies: Guided Hands-On Practice',
        'Project Case Studies: Common Mistakes and Debugging',
        'Project Case Studies: Design Choices and Trade-offs',
        'Project Case Studies: Testing and Quality Checks',
        'Project Case Studies: Real-World Use Case',
        'Project Case Studies: Module Challenge and Review',
        'GitHub and Live Demo Presentation: Core Concepts and Vocabulary',
        'GitHub and Live Demo Presentation: How It Works Step by Step',
        'GitHub and Live Demo Presentation: Tools, Setup and Workflow',
        'GitHub and Live Demo Presentation: Worked Example',
        'GitHub and Live Demo Presentation: Guided Hands-On Practice',
        'GitHub and Live Demo Presentation: Common Mistakes and Debugging',
        'GitHub and Live Demo Presentation: Design Choices and Trade-offs',
        'GitHub and Live Demo Presentation: Testing and Quality Checks',
        'GitHub and Live Demo Presentation: Real-World Use Case',
        'GitHub and Live Demo Presentation: Module Challenge and Review',
        'LinkedIn and Professional Presence: Core Concepts and Vocabulary',
        'LinkedIn and Professional Presence: How It Works Step by Step',
        'LinkedIn and Professional Presence: Tools, Setup and Workflow',
        'LinkedIn and Professional Presence: Worked Example',
        'LinkedIn and Professional Presence: Guided Hands-On Practice',
        'LinkedIn and Professional Presence: Common Mistakes and Debugging',
        'LinkedIn and Professional Presence: Design Choices and Trade-offs',
        'LinkedIn and Professional Presence: Testing and Quality Checks',
        'LinkedIn and Professional Presence: Real-World Use Case',
        'LinkedIn and Professional Presence: Module Challenge and Review',
        'Review, Accessibility and Iteration: Core Concepts and Vocabulary',
        'Review, Accessibility and Iteration: How It Works Step by Step',
        'Review, Accessibility and Iteration: Tools, Setup and Workflow',
        'Review, Accessibility and Iteration: Worked Example',
        'Review, Accessibility and Iteration: Guided Hands-On Practice',
        'Review, Accessibility and Iteration: Common Mistakes and Debugging',
        'Review, Accessibility and Iteration: Design Choices and Trade-offs',
        'Review, Accessibility and Iteration: Testing and Quality Checks',
        'Review, Accessibility and Iteration: Real-World Use Case',
        'Review, Accessibility and Iteration: Module Challenge and Review',
        'Portfolio Launch Capstone: Core Concepts and Vocabulary',
        'Portfolio Launch Capstone: How It Works Step by Step',
        'Portfolio Launch Capstone: Tools, Setup and Workflow',
        'Portfolio Launch Capstone: Worked Example',
        'Portfolio Launch Capstone: Guided Hands-On Practice',
        'Portfolio Launch Capstone: Common Mistakes and Debugging',
        'Portfolio Launch Capstone: Design Choices and Trade-offs',
        'Portfolio Launch Capstone: Testing and Quality Checks',
        'Portfolio Launch Capstone: Real-World Use Case',
        'Portfolio Launch Capstone: Module Challenge and Review',
    ]),
    'Hackathon Project Development': ('🚀', [
        'Finding a Useful Problem: Core Concepts and Vocabulary',
        'Finding a Useful Problem: How It Works Step by Step',
        'Finding a Useful Problem: Tools, Setup and Workflow',
        'Finding a Useful Problem: Worked Example',
        'Finding a Useful Problem: Guided Hands-On Practice',
        'Finding a Useful Problem: Common Mistakes and Debugging',
        'Finding a Useful Problem: Design Choices and Trade-offs',
        'Finding a Useful Problem: Testing and Quality Checks',
        'Finding a Useful Problem: Real-World Use Case',
        'Finding a Useful Problem: Module Challenge and Review',
        'Team Roles and Collaboration: Core Concepts and Vocabulary',
        'Team Roles and Collaboration: How It Works Step by Step',
        'Team Roles and Collaboration: Tools, Setup and Workflow',
        'Team Roles and Collaboration: Worked Example',
        'Team Roles and Collaboration: Guided Hands-On Practice',
        'Team Roles and Collaboration: Common Mistakes and Debugging',
        'Team Roles and Collaboration: Design Choices and Trade-offs',
        'Team Roles and Collaboration: Testing and Quality Checks',
        'Team Roles and Collaboration: Real-World Use Case',
        'Team Roles and Collaboration: Module Challenge and Review',
        'Idea Validation and Scope: Core Concepts and Vocabulary',
        'Idea Validation and Scope: How It Works Step by Step',
        'Idea Validation and Scope: Tools, Setup and Workflow',
        'Idea Validation and Scope: Worked Example',
        'Idea Validation and Scope: Guided Hands-On Practice',
        'Idea Validation and Scope: Common Mistakes and Debugging',
        'Idea Validation and Scope: Design Choices and Trade-offs',
        'Idea Validation and Scope: Testing and Quality Checks',
        'Idea Validation and Scope: Real-World Use Case',
        'Idea Validation and Scope: Module Challenge and Review',
        'MVP and User Journey: Core Concepts and Vocabulary',
        'MVP and User Journey: How It Works Step by Step',
        'MVP and User Journey: Tools, Setup and Workflow',
        'MVP and User Journey: Worked Example',
        'MVP and User Journey: Guided Hands-On Practice',
        'MVP and User Journey: Common Mistakes and Debugging',
        'MVP and User Journey: Design Choices and Trade-offs',
        'MVP and User Journey: Testing and Quality Checks',
        'MVP and User Journey: Real-World Use Case',
        'MVP and User Journey: Module Challenge and Review',
        'Technical Architecture and Stack: Core Concepts and Vocabulary',
        'Technical Architecture and Stack: How It Works Step by Step',
        'Technical Architecture and Stack: Tools, Setup and Workflow',
        'Technical Architecture and Stack: Worked Example',
        'Technical Architecture and Stack: Guided Hands-On Practice',
        'Technical Architecture and Stack: Common Mistakes and Debugging',
        'Technical Architecture and Stack: Design Choices and Trade-offs',
        'Technical Architecture and Stack: Testing and Quality Checks',
        'Technical Architecture and Stack: Real-World Use Case',
        'Technical Architecture and Stack: Module Challenge and Review',
        'Data, APIs and AI Integration: Core Concepts and Vocabulary',
        'Data, APIs and AI Integration: How It Works Step by Step',
        'Data, APIs and AI Integration: Tools, Setup and Workflow',
        'Data, APIs and AI Integration: Worked Example',
        'Data, APIs and AI Integration: Guided Hands-On Practice',
        'Data, APIs and AI Integration: Common Mistakes and Debugging',
        'Data, APIs and AI Integration: Design Choices and Trade-offs',
        'Data, APIs and AI Integration: Testing and Quality Checks',
        'Data, APIs and AI Integration: Real-World Use Case',
        'Data, APIs and AI Integration: Module Challenge and Review',
        'Rapid Prototyping and Build: Core Concepts and Vocabulary',
        'Rapid Prototyping and Build: How It Works Step by Step',
        'Rapid Prototyping and Build: Tools, Setup and Workflow',
        'Rapid Prototyping and Build: Worked Example',
        'Rapid Prototyping and Build: Guided Hands-On Practice',
        'Rapid Prototyping and Build: Common Mistakes and Debugging',
        'Rapid Prototyping and Build: Design Choices and Trade-offs',
        'Rapid Prototyping and Build: Testing and Quality Checks',
        'Rapid Prototyping and Build: Real-World Use Case',
        'Rapid Prototyping and Build: Module Challenge and Review',
        'Testing, Demo and Pitch: Core Concepts and Vocabulary',
        'Testing, Demo and Pitch: How It Works Step by Step',
        'Testing, Demo and Pitch: Tools, Setup and Workflow',
        'Testing, Demo and Pitch: Worked Example',
        'Testing, Demo and Pitch: Guided Hands-On Practice',
        'Testing, Demo and Pitch: Common Mistakes and Debugging',
        'Testing, Demo and Pitch: Design Choices and Trade-offs',
        'Testing, Demo and Pitch: Testing and Quality Checks',
        'Testing, Demo and Pitch: Real-World Use Case',
        'Testing, Demo and Pitch: Module Challenge and Review',
        'Submission, Ethics and Team Retrospective: Core Concepts and Vocabulary',
        'Submission, Ethics and Team Retrospective: How It Works Step by Step',
        'Submission, Ethics and Team Retrospective: Tools, Setup and Workflow',
        'Submission, Ethics and Team Retrospective: Worked Example',
        'Submission, Ethics and Team Retrospective: Guided Hands-On Practice',
        'Submission, Ethics and Team Retrospective: Common Mistakes and Debugging',
        'Submission, Ethics and Team Retrospective: Design Choices and Trade-offs',
        'Submission, Ethics and Team Retrospective: Testing and Quality Checks',
        'Submission, Ethics and Team Retrospective: Real-World Use Case',
        'Submission, Ethics and Team Retrospective: Module Challenge and Review',
        'Hackathon Capstone: Core Concepts and Vocabulary',
        'Hackathon Capstone: How It Works Step by Step',
        'Hackathon Capstone: Tools, Setup and Workflow',
        'Hackathon Capstone: Worked Example',
        'Hackathon Capstone: Guided Hands-On Practice',
        'Hackathon Capstone: Common Mistakes and Debugging',
        'Hackathon Capstone: Design Choices and Trade-offs',
        'Hackathon Capstone: Testing and Quality Checks',
        'Hackathon Capstone: Real-World Use Case',
        'Hackathon Capstone: Module Challenge and Review',
    ]),
    'Artificial Intelligence': ('🤖', [ 'Introduction to Artificial Intelligence', 'History and Evolution of Artificial Intelligence', 'Types of Artificial Intelligence', 'Narrow AI and General AI', 'AI, Machine Learning and Deep Learning', 'Real-World Applications of AI', 'AI in Education and Healthcare', 'AI in Business and Industry', 'Benefits and Limitations of AI', 'AI Ethics and Responsible Development', 'Intelligent Agents and Environments', 'Types of Intelligent Agents', 'Rational Agents and Decision Making', 'Problem Solving with AI', 'State Space Representation', 'Uninformed Search Strategies', 'Breadth-First Search', 'Depth-First Search', 'Uniform Cost Search', 'Depth-Limited and Iterative Deepening Search', 'Informed Search Strategies', 'Heuristic Functions', 'Greedy Best-First Search', 'A* Search Algorithm', 'Comparing Search Algorithms', 'Constraint Satisfaction Problems', 'Constraint Variables and Domains', 'Backtracking Search', 'Constraint Propagation', 'Game Playing in AI', 'Minimax Algorithm', 'Alpha-Beta Pruning', 'Introduction to Knowledge Representation', 'Facts and Rules', 'Propositional Logic', 'Predicate Logic', 'Inference and Reasoning', 'Forward Chaining', 'Backward Chaining', 'Knowledge-Based Systems', 'Introduction to Expert Systems', 'Building a Simple Rule-Based System', 'Introduction to Machine Learning', 'Supervised Learning Fundamentals', 'Unsupervised Learning Fundamentals', 'Reinforcement Learning Fundamentals', 'Training Data and Features', 'Model Training and Evaluation', 'Overfitting and Underfitting', 'Introduction to Neural Networks', 'Introduction to Natural Language Processing', 'Text Processing Fundamentals', 'Introduction to Computer Vision', 'Image Recognition Fundamentals', 'Speech Recognition Fundamentals', 'Introduction to Robotics', 'Sensors and Actuators', 'AI Planning and Scheduling', 'Decision Trees and Rule-Based Decisions', 'Probabilistic Reasoning', 'Introduction to Fuzzy Logic', 'AI and Data Representation', 'Introduction to Generative AI', 'Large Language Model Fundamentals', 'Prompt Engineering Fundamentals', 'AI Assistants and Chatbots', 'Retrieval-Augmented Generation Basics', 'AI Tools and API Integration', 'Building a Simple AI Chatbot', 'Building an AI-Powered Application', 'AI Model Selection and Comparison', 'Evaluating AI System Performance', 'Accuracy, Precision and Recall', 'Bias and Fairness in AI', 'Privacy and Data Protection', 'AI Security and Safety', 'Explainable Artificial Intelligence', 'Human-AI Interaction', 'Responsible AI Development', 'AI Project Planning', 'Preparing an AI Development Environment', 'Working with AI Libraries', 'Building a Rule-Based AI Project', 'Building a Search-Based AI Project', 'Building a Simple Recommendation System', 'Building an AI-Powered Web Application', 'Testing and Debugging AI Applications', 'Deploying an AI Application', 'Monitoring AI System Performance', 'AI Project Documentation', 'AI Research and Emerging Technologies', 'Future Trends in Artificial Intelligence', 'Artificial Intelligence Capstone: Problem Definition', 'Artificial Intelligence Capstone: Data and Design', 'Artificial Intelligence Capstone: Implementation', 'Artificial Intelligence Capstone: Testing and Evaluation', 'Artificial Intelligence Capstone: Deployment and Presentation', ]),
    'Git & GitHub': ('🐙', [ 'Introduction to Version Control', 'Why Version Control Matters', 'Types of Version Control Systems', 'Introduction to Git', 'Understanding Git Architecture', 'Installing Git on Windows', 'Installing Git on Linux and macOS', 'Configuring Git for the First Time', 'Setting Your Git Username and Email', 'Using Git Bash and the Terminal', 'Understanding Repositories', 'Creating Your First Git Repository', 'Understanding the Working Directory', 'The Staging Area and Repository', 'Tracking Files with Git', 'Using git status', 'Adding Files with git add', 'Saving Changes with git commit', 'Writing Meaningful Commit Messages', 'Viewing Commit History with git log', 'Understanding Git Differences', 'Using git diff', 'Ignoring Files with .gitignore', 'Removing Files from Git Tracking', 'Renaming and Moving Files', 'Understanding Git Branches', 'Creating a New Branch', 'Switching Between Branches', 'Using git switch and git checkout', 'Listing Local Branches', 'Renaming and Deleting Branches', 'Merging Branches', 'Understanding Merge Conflicts', 'Resolving Merge Conflicts', 'Completing a Merge', 'Understanding Fast-Forward Merges', 'Introduction to Merge Strategies', 'Undoing Changes in Git', 'Using git restore', 'Using git reset', 'Using git revert', 'Understanding Detached HEAD', 'Introduction to Git Stash', 'Saving Changes with git stash', 'Restoring Stashed Changes', 'Introduction to Remote Repositories', 'Introduction to GitHub', 'Creating a GitHub Account', 'Understanding GitHub Repositories', 'Creating a Repository on GitHub', 'Connecting a Local Repository to GitHub', 'Adding a Remote with git remote', 'Pushing Code with git push', 'Downloading Changes with git fetch', 'Updating Code with git pull', 'Cloning a GitHub Repository', 'Understanding HTTPS and SSH Authentication', 'Setting Up SSH Keys for GitHub', 'Managing GitHub Personal Access Tokens', 'Creating and Writing a README.md File', 'Using Markdown in GitHub', 'Adding Images and Documentation', 'Understanding GitHub Issues', 'Creating and Managing Issues', 'Introduction to Pull Requests', 'Creating a Pull Request', 'Reviewing Pull Requests', 'Requesting Changes and Approving Code', 'Merging Pull Requests', 'Forking Repositories', 'Contributing to Open-Source Projects', 'Understanding GitHub Discussions', 'Managing Repository Settings', 'Working with Collaborators', 'Understanding Repository Permissions', 'Creating GitHub Releases', 'Using GitHub Tags', 'Introduction to GitHub Projects', 'Managing Tasks with GitHub Projects', 'Introduction to GitHub Actions', 'Understanding Basic CI Workflows', 'Automating Repository Tasks', 'Git Branching Workflows', 'Feature Branch Workflow', 'Git Flow Fundamentals', 'Collaborating on Team Projects', 'Maintaining a Clean Commit History', 'Common Git Errors and Solutions', 'Recovering Lost Changes', 'Git Security Best Practices', 'Protecting Secrets and API Keys', 'Writing Professional Repository Documentation', 'Building a GitHub Portfolio', 'Publishing a Project on GitHub', 'Git & GitHub Capstone: Creating a Repository', 'Git & GitHub Capstone: Branching and Collaboration', 'Git & GitHub Capstone: Pull Request and Review', 'Git & GitHub Capstone: Documentation and Release', 'Git & GitHub Capstone: Final Portfolio Project', ])
})

LEARNING_CONTENT = {}
for category, (icon, titles) in curricula.items():
    sections = []
    for index, title in enumerate(titles):
        example, output = examples.get(category, examples["Computer Science"])
        # Use the shared practical example in every section, but explain how it relates to the current lesson.
        content = (
            f"{explanations.get(category, explanations['Computer Science'])}\n\n"
            f"📌 Lesson focus\n{title}: learn the core idea first, then connect it to a small practical task. "
            "When a concept feels difficult, break it into inputs, the steps performed, and the result.\n\n"
            f"💡 Example\n{example}\n\n"
            f"What this shows: {output}\n\n"
            f"🧪 Try it yourself\n{exercises.get(category, exercises['Computer Science'])}\n\n"
            "✅ Remember: change one thing at a time, run or review the example, and explain the result in your own words. "
            "For security-related work, practise only in systems you own or are authorised to test."
        )
        sections.append({"title": title, "content": content})
    LEARNING_CONTENT[category] = {
        "title": category,
        "level": "Beginner to Intermediate",
        "icon": icon,
        "sections": sections,
    }

learning_content = LEARNING_CONTENT

# ============================================================
# AI TORA — DETAILED PYTHON LESSONS (BATCH 1: LESSONS 1–10)
# Each lesson includes an explanation, example, output,
# practice exercise, solution, and key takeaways.
# ============================================================

PYTHON_DETAILED_LESSONS = {
    "Introduction to Python": {
        "explanation": """
Python is a high-level, general-purpose programming language.
Its readable syntax makes it suitable for beginners as well as
professional developers.

Python is used in web development, automation, data analysis,
artificial intelligence, machine learning, scientific computing,
and software development.

A Python program is a set of instructions that the computer
executes using the Python interpreter.
""",
        "example": """print("Hello, AI Tora!")
print("Welcome to Python programming.")""",
        "output": """Hello, AI Tora!
Welcome to Python programming.""",
        "exercise": "Write a Python program that prints your name, your course, and your favourite programming language.",
        "solution": """print("My name is Sri Devi")
print("I study Computer Science")
print("My favourite programming language is Python")""",
        "takeaways": [
            "Python is a general-purpose programming language.",
            "Python code is executed by an interpreter.",
            "The print() function displays information.",
            "Python is widely used in AI, automation, and web development."
        ]
    },

    "Installing Python": {
        "explanation": """
Before running Python programs, you need a Python interpreter
installed on your computer.

Download Python from the official Python website and follow
the installer instructions for your operating system.

On Windows, enable the option to add Python to PATH if the
installer offers it. This makes the python command available
from the terminal.

After installation, open a terminal and check your version.
""",
        "example": """python --version""",
        "output": """Example:
Python 3.13.7

Your version number may be different.""",
        "exercise": "Open your terminal and check whether Python is installed. Write down the version displayed.",
        "solution": """python --version

# If the command is not recognized on Windows, try:
py --version""",
        "takeaways": [
            "The Python interpreter runs Python programs.",
            "Use a version-check command to verify installation.",
            "The installed Python version may differ from examples.",
            "Use the official Python website to obtain the installer."
        ]
    },

    "Setting Up VS Code for Python": {
        "explanation": """
Visual Studio Code (VS Code) is a code editor that supports
Python through extensions.

To get started, install VS Code and the Python interpreter.
Open VS Code, install Microsoft's Python extension, and open
a folder for your Python projects.

Create a file ending in .py, such as hello.py. Select the
correct Python interpreter if VS Code asks you to choose one.

You can run your code through the Run button or the integrated
terminal.
""",
        "example": """# Save this in a file named hello.py
print("Python is ready!")""",
        "output": """Python is ready!""",
        "exercise": "Create a file called practice.py in VS Code and make it print three lines about yourself.",
        "solution": """print("Hello!")
print("I am learning Python.")
print("I am building projects with AI Tora.")""",
        "takeaways": [
            "VS Code is a code editor, not the Python interpreter itself.",
            "Install the Python extension for Python-specific support.",
            "Save Python programs with the .py extension.",
            "Make sure VS Code uses the intended Python interpreter."
        ]
    },

    "Your First Python Program": {
        "explanation": """
A Python program contains instructions that the interpreter
executes.

The print() function displays text, numbers, and other values.
Text is written inside quotation marks.

Python generally executes statements in order, from top to
bottom. You can write multiple statements on separate lines.
""",
        "example": """print("Hello, world!")
print(10)
print(5 + 3)""",
        "output": """Hello, world!
10
8""",
        "exercise": "Write a program that displays a welcome message and calculates 12 + 8.",
        "solution": """print("Welcome to Python!")
print(12 + 8)""",
        "takeaways": [
            "print() displays values.",
            "Strings are commonly enclosed in single or double quotes.",
            "Python executes statements in sequence.",
            "Arithmetic expressions can be evaluated inside print()."
        ]
    },

    "Python Syntax and Indentation": {
        "explanation": """
Syntax refers to the rules used to write valid Python code.

Indentation means the spaces at the beginning of a line.
Python uses indentation to define blocks of code, such as the
body of an if statement, loop, or function.

Four spaces per indentation level is a common convention.
Statements in the same block should use consistent indentation.

Incorrect indentation can cause an IndentationError or change
the structure of your program.
""",
        "example": """age = 20

if age >= 18:
    print("You are an adult.")
    print("You can continue.")""",
        "output": """You are an adult.
You can continue.""",
        "exercise": "Create an if statement that prints 'Eligible' when marks are at least 50. Indent the print statement correctly.",
        "solution": """marks = 75

if marks >= 50:
    print("Eligible")""",
        "takeaways": [
            "Syntax rules define valid Python code.",
            "Indentation identifies code blocks.",
            "Use consistent indentation, commonly four spaces.",
            "A colon introduces the body of many compound statements."
        ]
    },

    "Comments and Documentation": {
        "explanation": """
Comments explain code to people reading it. Python ignores
ordinary comments during program execution.

A single-line comment begins with the # character.

Docstrings are string literals commonly placed at the beginning
of a module, function, or class to document its purpose.
Triple-quoted strings are often used for docstrings.

Good documentation explains why code exists or how it should
be used, without repeating every obvious instruction.
""",
        "example": '''# Calculate the total price
price = 100
quantity = 3

total = price * quantity
print(total)


def greet():
    """Display a welcome message."""
    print("Welcome!")''',
        "output": """300""",
        "exercise": "Write a function named show_course() with a docstring and a comment explaining what the function does.",
        "solution": '''def show_course():
    """Display the course name."""
    # Print the course name
    print("Python Programming")


show_course()''',
        "takeaways": [
            "Use # for ordinary single-line comments.",
            "Docstrings document modules, functions, and classes.",
            "Useful comments explain intent and important decisions.",
            "Keep comments accurate when code changes."
        ]
    },

    "Variables and Naming Rules": {
        "explanation": """
A variable is a name that refers to a value.

In Python, you can create a variable by assigning a value
with the = operator. You do not normally need to declare
the variable's type in advance.

Variable names can contain letters, digits, and underscores,
but they cannot start with a digit. Names are case-sensitive,
so score and Score are different names.

Use descriptive names such as student_name instead of unclear
names such as x when the meaning matters.
""",
        "example": """student_name = "Sri"
age = 19
course = "Computer Science"

print(student_name)
print(age)
print(course)""",
        "output": """Sri
19
Computer Science""",
        "exercise": "Create variables for a product name, price, and quantity. Print all three values.",
        "solution": """product_name = "Notebook"
price = 40
quantity = 2

print(product_name)
print(price)
print(quantity)""",
        "takeaways": [
            "Use = to assign a value to a variable.",
            "Python variable names are case-sensitive.",
            "Names cannot begin with a digit.",
            "Use descriptive names and snake_case for ordinary variables."
        ]
    },

    "Python Data Types": {
        "explanation": """
A data type describes the kind of value an object represents.

Common built-in Python types include:

int: whole numbers, such as 10
float: decimal numbers, such as 3.14
str: text, such as "Python"
bool: True or False
list: an ordered, mutable collection
tuple: an ordered, immutable collection
dict: a collection of key-value pairs
set: a collection of distinct elements

Use type(value) to inspect a value's type.
""",
        "example": """age = 19
height = 1.65
name = "Sri"
is_learning = True
subjects = ["Python", "SQL"]

print(type(age))
print(type(height))
print(type(name))
print(type(is_learning))
print(type(subjects))""",
        "output": """<class 'int'>
<class 'float'>
<class 'str'>
<class 'bool'>
<class 'list'>""",
        "exercise": "Create one variable each containing an integer, float, string, and Boolean. Print the type of each variable.",
        "solution": """count = 10
price = 25.5
language = "Python"
is_active = True

print(type(count))
print(type(price))
print(type(language))
print(type(is_active))""",
        "takeaways": [
            "Python has several built-in data types.",
            "int represents integers and float represents floating-point numbers.",
            "str stores text and bool represents truth values.",
            "Use type() to inspect an object's type."
        ]
    },

    "Type Conversion": {
        "explanation": """
Type conversion changes a value from one type to another.

Common conversion functions include int(), float(), str(),
and bool().

For example, int("25") converts a valid integer string to 25.
float("3.5") converts a numeric string to a floating-point
number.

Not every conversion is valid. For example, int("hello")
raises a ValueError because the text is not a valid integer.

Input received through input() is a string, so numeric input
usually needs to be converted before arithmetic.
""",
        "example": """age_text = "19"
age = int(age_text)

price = float("49.50")
message = str(age)

print(age + 1)
print(price)
print(message)""",
        "output": """20
49.5
19""",
        "exercise": "Read a number as text, convert it to an integer, and print the number multiplied by 2.",
        "solution": """number_text = "12"
number = int(number_text)

print(number * 2)""",
        "takeaways": [
            "Use int(), float(), and str() for common conversions.",
            "input() returns a string.",
            "Invalid conversions can raise ValueError.",
            "Choose a conversion appropriate for the data."
        ]
    },

    "Taking User Input": {
        "explanation": """
The input() function lets a program receive text from a user.

It can display a prompt before waiting for the user to type
something. The returned value is a string.

Convert the value when you need a number. For example,
int(input(...)) can read an integer, while float(input(...))
can read a decimal number.

In larger programs, consider handling invalid input so the
program can respond helpfully instead of crashing.
""",
        "example": '''name = input("Enter your name: ")
print("Hello,", name)''',
        "output": '''Enter your name: Sri
Hello, Sri''',
        "exercise": "Ask the user for their name and favourite programming language, then display a sentence containing both.",
        "solution": '''name = input("Enter your name: ")
language = input("Enter your favourite language: ")

print(name, "likes", language)''',
        "takeaways": [
            "input() reads text entered by the user.",
            "The result of input() is a string.",
            "Convert numeric input before performing arithmetic.",
            "Use clear prompts to help users understand what to enter."
        ]
    },
}



# ------------------------------------------------------------
# Integrated detailed Python lesson batches (lessons 11-30)
# These dictionaries are merged into PYTHON_DETAILED_LESSONS below.
# ------------------------------------------------------------


PYTHON_LESSONS_BATCH2 = {

    # --------------------------------------------------------
    # LESSON 11
    # --------------------------------------------------------
    "Printing and Formatting Output": {
        "objectives": [
            "Use print() to display text, numbers, and variables.",
            "Print several values in one call and control the gap with sep.",
            "Control how a line ends with end.",
            "Use escape sequences such as \\n, \\t, \\\\ and \\\" correctly.",
            "Avoid the common errors that happen when mixing text and numbers.",
        ],
        "prerequisites": [
            "Your First Python Program",
            "Variables and Naming Rules",
            "Python Data Types",
        ],
        "explanation": r"""
print() is the built-in function that shows information on the screen.
It is the first way most programmers see what their code is doing.

You can give print() as many values as you like, separated by commas.
Python converts each value to text, puts one space between them, and
finishes with a new line. These two defaults can be changed with the
keyword arguments sep (the separator) and end (what is printed last).

Text can contain escape sequences. An escape sequence starts with a
backslash and stands for a character that is hard to type: \n is a new
line, \t is a tab, \\ is one backslash, and \" is a double quote inside
a double-quoted string.

You can also join strings with +, but + only works when both sides are
strings. A number must first be converted with str(). Using commas
avoids this problem, because print() converts each value for you.

Python also has f-strings, such as f"{name} scored {marks}", which
insert variables into text. They are covered fully in the lesson
"String Formatting with f-Strings"; here you only see one.
""",
        "terminology": {
            "function": "A named block of code that does a job when you call it, such as print().",
            "argument": "A value you give to a function inside its brackets.",
            "sep": "A keyword argument of print() that sets the text placed between values. Default: one space.",
            "end": "A keyword argument of print() that sets the text printed after the last value. Default: a new line.",
            "escape sequence": "A backslash followed by a character that represents something special, such as \\n or \\t.",
            "concatenation": "Joining strings end to end with the + operator.",
        },
        "how_it_works": r"""
When Python runs print("Name:", name), it works through these steps:

1. It evaluates each argument from left to right.
2. It converts each value to a string, as if by calling str().
3. It joins the strings with the sep text (a space unless you change it).
4. It writes the joined text to the screen, followed by the end text
   (a new line unless you change it).

Because end is a new line by default, each print() normally starts on a
fresh line. Setting end="" or end="..." keeps the next output on the
same line.
""",
        "steps": [
            "Store the data in variables: name = \"Asha\" and marks = 87.5.",
            "Print a label and a value together: print(\"Name:\", name). The comma adds a space for you.",
            "Change the separator: print(\"Name\", \"Marks\", sep=\" | \") puts a bar between the two words.",
            "Keep the cursor on the same line: print(\"Loading\", end=\"...\") prints Loading... and the next print continues there.",
            "Add special characters: \\n starts a new line and \\t inserts a tab.",
            "Print characters that are special in strings: \\\" for a quote and \\\\ for a backslash.",
        ],
        "applications": [
            "Console programs show results, menus, and messages to users.",
            "Developers print variable values to find bugs (print debugging).",
            "Scripts display progress such as 'Processing file 3 of 10'.",
            "Command-line tools print neat tables using tabs and separators.",
        ],
        "example": r"""name = "Asha"
marks = 87.5

print("Name:", name)
print("Marks:", marks)
print("Name", "Marks", sep=" | ")
print("Loading", end="...")
print("done")
print("Line one\nLine two")
print("Col1\tCol2\tCol3")
print("She said \"hi\"")
print("C:\\Users\\Asha")
print(f"{name} scored {marks}")""",
        "code_explanation": [
            "name = \"Asha\" and marks = 87.5: store a string and a float in variables.",
            "print(\"Name:\", name): two arguments, joined with a space, giving Name: Asha.",
            "print(\"Name\", \"Marks\", sep=\" | \"): sep replaces the default space with ' | '.",
            "print(\"Loading\", end=\"...\"): prints Loading and then '...' instead of a new line.",
            "print(\"done\"): continues on the same line, so the screen shows Loading...done.",
            "\\n inside the text: breaks the text into two lines.",
            "\\t inside the text: inserts a tab between the columns.",
            "\\\" inside the text: puts a real double quote in the output without ending the string.",
            "\\\\ inside the text: prints one backslash, which is needed in Windows paths.",
            "f\"{name} scored {marks}\": the f-string replaces each {} with the value of the variable.",
        ],
        "output": "Name: Asha\nMarks: 87.5\nName | Marks\nLoading...done\nLine one\nLine two\nCol1\tCol2\tCol3\nShe said \"hi\"\nC:\\Users\\Asha\nAsha scored 87.5",
        "common_mistakes": [
            {
                "mistake": "Forgetting the quotes around text: print(Hello)",
                "fix": "Python thinks Hello is a variable and raises NameError. Write print(\"Hello\").",
            },
            {
                "mistake": "Joining text and a number with +: print(\"Age: \" + 19)",
                "fix": "This raises TypeError. Use print(\"Age:\", 19) or print(\"Age: \" + str(19)).",
            },
            {
                "mistake": r"Writing a Windows path with single backslashes: print('C:\new')",
                "fix": r"\n is read as a new line. Write 'C:\\new', or use a raw string: r'C:\new'.",
            },
            {
                "mistake": "Using different quote marks at the two ends: print(\"Hello')",
                "fix": "This is a SyntaxError. Start and finish a string with the same kind of quote.",
            },
        ],
        "exercise": r"Store a student's name, subject, and mark in variables. Print three lines: (1) the heading REPORT CARD, (2) the name, subject, and mark on one line separated by ' - ' (use sep), and (3) a line that begins with a tab followed by Well done!",
        "solution": r"""name = "Ravi"
subject = "Maths"
mark = 91

print("REPORT CARD")
print(name, subject, mark, sep=" - ")
print("\tWell done!")""",
        "exercise_explanation": r"""
The heading is a plain print(). The second print() passes three values,
and sep=" - " replaces the default space, so no extra code is needed to
join them. The mark is a number, but print() converts it automatically.
The last line starts with \t, which adds a tab before the text.
""",
        "practice_questions": [
            {"q": "What does print(\"A\", \"B\") display?",
             "a": "A B. The two values are separated by a single space."},
            {"q": "How can you print A and B with nothing between them?",
             "a": "print(\"A\", \"B\", sep=\"\") prints AB."},
            {"q": "What does end=\"\" do?",
             "a": "It stops print() from adding a new line, so the next print() continues on the same line."},
            {"q": "Why does print(\"Score: \" + 90) fail, and how do you fix it?",
             "a": "+ cannot join a string and an integer. Use print(\"Score:\", 90) or print(\"Score: \" + str(90))."},
            {"q": "What does print(\"a\\tb\") show?",
             "a": "The letter a, then a tab space, then the letter b."},
        ],
        "takeaways": [
            "print() converts each value to text and adds a new line at the end.",
            "sep changes what goes between values; end changes what goes after the last one.",
            "Escape sequences start with a backslash: \\n, \\t, \\\\ and \\\".",
            "Use commas, str(), or f-strings to combine text and numbers.",
        ],
        "summary": "print() displays values on the screen. With sep and end you control spacing and line endings, and escape sequences let you add new lines, tabs, quotes, and backslashes. Combine text and numbers with commas or str(), not with a bare +.",
    },

    # --------------------------------------------------------
    # LESSON 12
    # --------------------------------------------------------
    "Arithmetic Operators": {
        "objectives": [
            "Use the seven arithmetic operators: + - * / // % **.",
            "Explain the difference between / and //.",
            "Use % to find remainders and to test whether a number is even.",
            "Predict results using the order of operations.",
            "Understand why 0.1 + 0.2 is not exactly 0.3.",
        ],
        "prerequisites": [
            "Variables and Naming Rules",
            "Python Data Types",
            "Printing and Formatting Output",
        ],
        "explanation": """
An operator is a symbol that tells Python to perform an operation. The
arithmetic operators work with numbers.

+ adds, - subtracts, * multiplies.
/ divides and always gives a float, even when the answer is whole:
10 / 2 is 5.0.
// is floor division. It divides and rounds down to the nearest whole
number: 17 // 5 is 3.
% is the modulo (remainder) operator: 17 % 5 is 2, because 17 is 3
fives plus 2 left over.
** raises a number to a power: 17 ** 2 is 289.

Python follows the usual order of operations: brackets first, then **,
then * / // %, then + and -. Operators at the same level are worked out
from left to right.

Floats are stored in binary, so some decimals cannot be stored exactly.
That is why 0.1 + 0.2 gives 0.30000000000000004. This is normal in
every language, and round() is the usual way to tidy the result.
""",
        "terminology": {
            "operator": "A symbol that performs an operation, such as + or *.",
            "operand": "A value an operator works on. In 5 + 3, the operands are 5 and 3.",
            "floor division": "Division that rounds the result down to a whole number (//).",
            "modulo": "The remainder left after division (%).",
            "precedence": "The rules that decide which operator is worked out first.",
            "floating-point error": "A tiny inaccuracy that appears because some decimals cannot be stored exactly in binary.",
        },
        "how_it_works": """
Python reads an expression such as 2 + 3 * 4 and uses precedence to decide
the order: multiplication comes before addition, so 3 * 4 is worked out
first (12) and then 2 + 12 gives 14. Brackets change the order: in
(2 + 3) * 4 the sum is done first, giving 20.

For floor division, Python divides and then moves down to the next lower
whole number. For positive numbers this looks like cutting off the
decimal part. For negative numbers it goes further down: -17 // 5 is -4,
not -3. The modulo operator is linked to it: a % b always equals
a - (a // b) * b, which is why -17 % 5 is 3.
""",
        "steps": [
            "Store two numbers: a = 17 and b = 5.",
            "Use + - * to get 22, 12, and 85.",
            "Use / to get 3.4: this is true division and always returns a float.",
            "Use // to get 3: how many whole fives fit into 17.",
            "Use % to get 2: what is left after taking those 3 fives.",
            "Use ** to square 17 and get 289.",
            "Convert 135 minutes into hours and minutes with 135 // 60 and 135 % 60.",
        ],
        "applications": [
            "Shops calculate totals, tax, and discounts.",
            "Programs split seconds into hours, minutes, and seconds.",
            "Games use % to make things repeat, such as cycling through 4 colours.",
            "Even/odd checks use number % 2.",
            "Scientific and finance code uses ** for growth and powers.",
        ],
        "example": """a = 17
b = 5

print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)
print("Floor division:", a // b)
print("Remainder:", a % b)
print("Power:", a ** 2)
print(-17 // 5)
print(-17 % 5)
print(2 + 3 * 4)
print((2 + 3) * 4)
print(0.1 + 0.2)
print(round(0.1 + 0.2, 2))

total_minutes = 135
print(total_minutes // 60, "hours", total_minutes % 60, "minutes")""",
        "code_explanation": [
            "a = 17 and b = 5: two integers used in every calculation below.",
            "a + b, a - b, a * b: basic arithmetic giving 22, 12, and 85.",
            "a / b: true division, so the result is the float 3.4.",
            "a // b: floor division, so the result is the whole number 3.",
            "a % b: the remainder after dividing 17 by 5, which is 2.",
            "a ** 2: 17 squared, which is 289.",
            "-17 // 5 and -17 % 5: with a negative number, // rounds down to -4 and % gives 3.",
            "2 + 3 * 4: multiplication happens first, so the answer is 14.",
            "(2 + 3) * 4: the brackets force the addition first, so the answer is 20.",
            "0.1 + 0.2: shows the floating-point error; round(..., 2) rounds to 2 decimal places.",
            "total_minutes // 60 and total_minutes % 60: whole hours and the minutes left over.",
        ],
        "output": """Addition: 22
Subtraction: 12
Multiplication: 85
Division: 3.4
Floor division: 3
Remainder: 2
Power: 289
-4
3
14
20
0.30000000000000004
0.3
2 hours 15 minutes""",
        "common_mistakes": [
            {
                "mistake": "Using ^ for powers: 17 ^ 2",
                "fix": "In Python ^ is the bitwise XOR operator, and 17 ^ 2 gives 19. Use ** for powers: 17 ** 2 is 289.",
            },
            {
                "mistake": "Expecting 7 / 2 to give 3.",
                "fix": "/ always returns a float, so the answer is 3.5. Use 7 // 2 to get 3.",
            },
            {
                "mistake": "Dividing by zero: print(10 / 0)",
                "fix": "This raises ZeroDivisionError. Check that the divisor is not zero before dividing.",
            },
            {
                "mistake": "Forgetting the order of operations: 10 - 2 * 3 expected to be 24.",
                "fix": "Multiplication comes first, so the result is 4. Use brackets, (10 - 2) * 3, to get 24.",
            },
            {
                "mistake": "Comparing floats directly: 0.1 + 0.2 == 0.3",
                "fix": "This is False because of floating-point error. Use round(0.1 + 0.2, 2) == 0.3.",
            },
        ],
        "exercise": "A programme lasts 4000 seconds. Use // and % to print how many whole hours, minutes, and seconds this is, in the form: 1 hours 6 minutes 40 seconds.",
        "solution": """total_seconds = 4000

hours = total_seconds // 3600
remaining = total_seconds % 3600
minutes = remaining // 60
seconds = remaining % 60

print(hours, "hours", minutes, "minutes", seconds, "seconds")""",
        "exercise_explanation": """
There are 3600 seconds in an hour, so 4000 // 3600 gives 1 whole hour.
The remainder, 4000 % 3600, is 400 seconds that have not been used yet.
Dividing that remainder by 60 with // gives 6 whole minutes, and
400 % 60 leaves 40 seconds. The pattern is: // finds the whole units,
% keeps what is left for the next smaller unit.
""",
        "practice_questions": [
            {"q": "What is the value of 20 // 6 and of 20 % 6?",
             "a": "20 // 6 is 3 and 20 % 6 is 2, because 6 goes into 20 three times with 2 left over."},
            {"q": "What type of value does 8 / 2 produce?",
             "a": "A float: 4.0. The / operator always returns a float."},
            {"q": "What does 2 + 3 * 2 ** 2 evaluate to?",
             "a": "14. The power comes first (2 ** 2 = 4), then 3 * 4 = 12, then 2 + 12."},
            {"q": "How can you test whether a number n is even?",
             "a": "n % 2 == 0 is True when n is even, because an even number leaves no remainder when divided by 2."},
            {"q": "Why does 0.1 + 0.2 not print 0.3?",
             "a": "Some decimals cannot be stored exactly in binary, so a tiny error appears. round(0.1 + 0.2, 2) gives 0.3."},
        ],
        "takeaways": [
            "+ - * / // % ** are Python's seven arithmetic operators.",
            "/ always returns a float; // rounds down to a whole number.",
            "% gives the remainder and is useful for even/odd checks and repeating patterns.",
            "Brackets and precedence decide the order of calculation.",
            "Floats can carry tiny errors, so use round() when you display them.",
        ],
        "summary": "Arithmetic operators let Python calculate with numbers. Use / for true division, // for whole-number division, % for remainders, and ** for powers. Remember precedence, use brackets to be clear, and expect small float errors.",
    },

    # --------------------------------------------------------
    # LESSON 13
    # --------------------------------------------------------
    "Comparison Operators": {
        "objectives": [
            "Use ==, !=, >, <, >= and <= to compare values.",
            "Understand that a comparison produces True or False.",
            "Tell = (assignment) apart from == (comparison).",
            "Compare numbers and strings, and use chained comparisons.",
            "Explain why comparing floats needs care.",
        ],
        "prerequisites": [
            "Python Data Types",
            "Variables and Naming Rules",
            "Arithmetic Operators",
        ],
        "explanation": """
A comparison operator checks how two values relate and produces a
Boolean value: True or False.

== equal to
!= not equal to
>  greater than
<  less than
>= greater than or equal to
<= less than or equal to

The single = is assignment: it stores a value in a variable. The double
== is a question: "are these equal?"

Numbers compare by value, so 5 == 5.0 is True even though one is an int
and one is a float. A string and a number are never equal: "5" == 5 is
False.

Strings compare character by character using their Unicode code
numbers. This means capital letters come before lowercase ones:
"Apple" < "apple" is True, because "A" (65) is less than "a" (97).

Python lets you chain comparisons the way you write them in maths:
10 < 15 < 20 means 10 < 15 and 15 < 20.
""",
        "terminology": {
            "Boolean": "A value that is either True or False.",
            "comparison operator": "An operator that compares two values and returns a Boolean.",
            "assignment": "Storing a value in a variable with a single =.",
            "equality": "Checking whether two values are the same with ==.",
            "chained comparison": "Several comparisons in one expression, such as 1 < x < 10.",
            "Unicode code point": "The number given to each character, used when strings are compared.",
        },
        "how_it_works": """
Python evaluates the left value and the right value, applies the
operator, and returns True or False. The result is an ordinary value:
you can print it, store it in a variable, or use it later in an if
statement.

For two strings, Python compares the first characters. If they differ,
that decides the result. If they are the same, it moves on to the next
characters. If one string runs out first, the shorter one is smaller.

For a chained comparison like 10 < 15 < 20, Python checks each pair
and returns True only if every pair is True.
""",
        "steps": [
            "Create age = 18 and test it with == 18. The answer is True.",
            "Test age != 18. The answer is False because the values are equal.",
            "Test age > 17 (True) and age < 18 (False): the boundary matters.",
            "Test age >= 18 (True) and age <= 17 (False) to include the boundary value.",
            "Compare strings: \"apple\" < \"banana\" is True because a comes before b.",
            "Compare \"Apple\" < \"apple\": True, because capital A has a smaller code than a.",
            "Compare 5 == 5.0 (True) and \"5\" == 5 (False) to see that type matters for text.",
            "Use a chained comparison, 10 < 15 < 20, to test a range.",
        ],
        "applications": [
            "Checking whether a password matches the saved one.",
            "Deciding whether a student passed by comparing marks to a pass mark.",
            "Checking that a value is inside an allowed range, such as an age field.",
            "Sorting names and numbers.",
            "Games compare a score to a high score.",
        ],
        "example": """age = 18

print(age == 18)
print(age != 18)
print(age > 17)
print(age < 18)
print(age >= 18)
print(age <= 17)

print("apple" < "banana")
print("Apple" < "apple")
print(5 == 5.0)
print("5" == 5)
print(10 < 15 < 20)""",
        "code_explanation": [
            "age = 18: a single = stores the number 18 in the variable age.",
            "age == 18: asks whether age equals 18, giving True.",
            "age != 18: asks whether age is different from 18, giving False.",
            "age > 17: 18 is greater than 17, giving True.",
            "age < 18: 18 is not less than 18, giving False.",
            "age >= 18: greater than or equal to 18, giving True.",
            "age <= 17: 18 is not 17 or less, giving False.",
            "\"apple\" < \"banana\": a comes before b, so True.",
            "\"Apple\" < \"apple\": capital A has a smaller Unicode number than a, so True.",
            "5 == 5.0: the values are equal even though the types differ, so True.",
            "\"5\" == 5: a string and a number are never equal, so False.",
            "10 < 15 < 20: a chained comparison that checks both pairs, so True.",
        ],
        "output": """True
False
True
False
True
False
True
True
True
False
True""",
        "common_mistakes": [
            {
                "mistake": "Using = instead of == in a test: if age = 18:",
                "fix": "This is a SyntaxError. Use == to compare: if age == 18:.",
            },
            {
                "mistake": "Comparing a string from input() with a number: input() == 18",
                "fix": "input() returns text, so the comparison is always False. Convert first: int(input()) == 18.",
            },
            {
                "mistake": "Assuming \"apple\" and \"Apple\" are equal.",
                "fix": "Strings are case-sensitive. Compare lowercase versions: word.lower() == \"apple\".",
            },
            {
                "mistake": "Choosing the wrong boundary: using > 18 when 18-year-olds should qualify.",
                "fix": "Use >= 18. Always test the exact boundary value.",
            },
        ],
        "exercise": "A student has marks = 62. The pass mark is 40 and a distinction needs 75 or more. Print whether the student passed and whether they got a distinction.",
        "solution": """marks = 62

print("Passed:", marks >= 40)
print("Distinction:", marks >= 75)""",
        "exercise_explanation": """
Each comparison is its own expression, and print() shows its True or
False result. The pass mark uses >= because a student with exactly 40
should pass. 62 is at least 40, so Passed is True, but 62 is below 75,
so Distinction is False.
""",
        "practice_questions": [
            {"q": "What is the difference between = and ==?",
             "a": "= stores a value in a variable. == compares two values and returns True or False."},
            {"q": "What does 7 != 7 return?",
             "a": "False, because the two values are equal."},
            {"q": "Is \"cat\" < \"dog\" True or False? Why?",
             "a": "True. The first letters differ, and c comes before d."},
            {"q": "What does 3 < 5 < 4 return?",
             "a": "False. 3 < 5 is True, but 5 < 4 is False, and both must be True."},
            {"q": "What type of value does a comparison produce?",
             "a": "A Boolean: True or False."},
        ],
        "takeaways": [
            "Comparison operators return True or False.",
            "= assigns a value; == compares values.",
            "Strings are compared by character codes and are case-sensitive.",
            "Chained comparisons such as 10 < x < 20 are allowed.",
            "Always test boundary values with >= and <=.",
        ],
        "summary": "Comparison operators ask questions about values and answer with True or False. Remember that == compares and = assigns, that strings are case-sensitive, and that boundaries decide between > and >=.",
    },

    # --------------------------------------------------------
    # LESSON 14
    # --------------------------------------------------------
    "Logical Operators": {
        "objectives": [
            "Combine conditions with and, or, and not.",
            "Read a truth table for each operator.",
            "Explain short-circuit evaluation.",
            "Use the order not, and, or when mixing operators.",
            "Avoid the common mistake of writing x == 1 or 2.",
        ],
        "prerequisites": [
            "Comparison Operators",
            "Python Data Types",
        ],
        "explanation": """
Logical operators combine or reverse Boolean values so you can express
more complex conditions.

and is True only when both sides are True.
or is True when at least one side is True.
not reverses a value: not True is False.

Truth tables:
True and True   -> True
True and False  -> False
False and False -> False
True or False   -> True
False or False  -> False
not True        -> False
not False       -> True

Python uses short-circuit evaluation. For and, if the left side is
False, the whole result must be False, so the right side is not run.
For or, if the left side is True, the right side is not run.

When different logical operators appear together, not is applied first,
then and, then or. Brackets make your intention clear.

In real code, and/or return one of their operands, not always a Boolean.
For example "" or "Guest" gives "Guest", because an empty string counts
as false. This is often used to supply a default value.
""",
        "terminology": {
            "logical operator": "An operator (and, or, not) that combines or reverses Boolean values.",
            "truth table": "A table listing every combination of inputs and the result.",
            "short-circuit evaluation": "Skipping the right-hand side when the left side already decides the result.",
            "truthy": "A value that counts as True in a condition, such as a non-empty string or a non-zero number.",
            "falsy": "A value that counts as False in a condition, such as 0, an empty string, an empty list, or None.",
            "compound condition": "A condition made by joining several simpler conditions.",
        },
        "how_it_works": """
For A and B, Python evaluates A first. If A is falsy, it returns A
immediately and never looks at B. If A is truthy, it evaluates and returns B.

For A or B, Python evaluates A first. If A is truthy, it returns A
immediately. Otherwise it evaluates and returns B.

For not A, Python evaluates A and returns the opposite Boolean.

Short-circuiting is why False and check() never calls check(), while
True and check() must call it to decide the result.
""",
        "steps": [
            "Set age = 20 and has_id = True.",
            "Test age >= 18 and has_id. Both parts are True, so the result is True.",
            "Test age < 18 or has_id. The left side is False, but the right side is True, so the result is True.",
            "Test not has_id. has_id is True, so not reverses it to False.",
            "Define check(), which prints a message and returns True, so you can see when it is called.",
            "Run False and check(): the left side is False, so check() is skipped.",
            "Run True or check(): the left side is True, so check() is skipped again.",
            "Run True and check(): Python must call check() to know the result.",
            "Use \"\" or \"Guest\" to supply a default name.",
        ],
        "applications": [
            "Login checks: correct username and correct password.",
            "Discounts: student or senior citizen.",
            "Form validation: a field is not empty and is shorter than 20 characters.",
            "Game rules: the player has a key and the door is not locked.",
            "Providing default values when the user gives no input.",
        ],
        "example": """age = 20
has_id = True

print(age >= 18 and has_id)
print(age < 18 or has_id)
print(not has_id)

def check():
    print("check called")
    return True

print(False and check())
print(True or check())
print(True and check())

name = "" or "Guest"
print(name)""",
        "code_explanation": [
            "age = 20 and has_id = True: two values used in the conditions.",
            "age >= 18 and has_id: both sides are True, so the result is True.",
            "age < 18 or has_id: the left side is False but the right side is True, so the result is True.",
            "not has_id: reverses True into False.",
            "def check(): defines a function that prints a message and returns True. The message shows when the function actually runs.",
            "False and check(): and cannot be True when the left side is False, so check() is never called.",
            "True or check(): or is already True when the left side is True, so check() is never called.",
            "True and check(): the left side is True, so Python must call check() to decide, and the message appears.",
            "\"\" or \"Guest\": the empty string is falsy, so or returns the right side, \"Guest\".",
        ],
        "output": """True
True
False
False
True
check called
True
Guest""",
        "common_mistakes": [
            {
                "mistake": "Writing if choice == 1 or 2:",
                "fix": "This is always True, because 2 alone is truthy. Write choice == 1 or choice == 2, or choice in (1, 2).",
            },
            {
                "mistake": "Writing age > 18 and < 30",
                "fix": "This is a SyntaxError. Repeat the variable: age > 18 and age < 30, or chain it: 18 < age < 30.",
            },
            {
                "mistake": "Forgetting the precedence of and over or: True or False and False",
                "fix": "and is worked out first, so this is True or (False and False), which is True. Use brackets to show what you mean.",
            },
            {
                "mistake": "Using & or | instead of and / or: age > 18 & age < 30",
                "fix": "& and | are bitwise operators and bind more tightly than comparisons, so this gives wrong results or an error. Use and / or.",
            },
        ],
        "exercise": "A cinema offers a discount to people aged 16 to 25 (inclusive) who are students. Set age = 22 and is_student = True, and print whether the person gets the discount.",
        "solution": """age = 22
is_student = True

gets_discount = 16 <= age <= 25 and is_student
print(gets_discount)""",
        "exercise_explanation": """
The range check 16 <= age <= 25 uses a chained comparison, and the
boundaries 16 and 25 are included because of <=. The and joins the range
check with is_student, so both must be True. With age 22 and a student,
both are True, so the result is True. If is_student were False, the
result would be False even with a valid age.
""",
        "practice_questions": [
            {"q": "What does True and False return?",
             "a": "False. and needs both sides to be True."},
            {"q": "What does False or True return?",
             "a": "True. or needs only one side to be True."},
            {"q": "What does not (5 > 3) return?",
             "a": "False. 5 > 3 is True, and not reverses it."},
            {"q": "Which part of False and print(\"hi\") is not executed?",
             "a": "print(\"hi\") is skipped. The left side is False, so and short-circuits."},
            {"q": "What does 0 or \"Python\" return?",
             "a": "\"Python\". 0 is falsy, so or returns the right side."},
        ],
        "takeaways": [
            "and needs both sides True; or needs at least one; not reverses a value.",
            "Python short-circuits: it skips the right side when the left side decides the result.",
            "not is applied first, then and, then or. Use brackets to be clear.",
            "Write each comparison fully: x == 1 or x == 2, not x == 1 or 2.",
            "or can supply a default value, because empty values are falsy.",
        ],
        "summary": "Logical operators build compound conditions. Use and when everything must be true, or when one is enough, and not to reverse a result. Short-circuiting and precedence decide what runs and in which order.",
    },

    # --------------------------------------------------------
    # LESSON 15
    # --------------------------------------------------------
    "Assignment and Membership Operators": {
        "objectives": [
            "Use the compound assignment operators +=, -=, *=, //=, %= and **=.",
            "Assign several variables at once and swap two values.",
            "Test whether a value is in a string, list, or dictionary with in.",
            "Use not in to test that something is missing.",
            "Know that in checks the keys of a dictionary, not its values.",
        ],
        "prerequisites": [
            "Variables and Naming Rules",
            "Arithmetic Operators",
            "Comparison Operators",
        ],
        "explanation": """
Assignment operators store values in variables. The basic one is =.
Compound assignment operators combine an operation with assignment:
score += 5 means score = score + 5. There is one for each arithmetic
operator: -=, *=, /=, //=, %= and **=.

Python also allows several assignments in one line. x, y = 3, 7 gives
x the value 3 and y the value 7. This makes swapping easy:
x, y = y, x exchanges the values without a temporary variable.

Membership operators test whether a value is present inside a
collection.

in is True when the value is found.
not in is True when the value is not found.

They work with strings (is this text inside that text?), lists, tuples,
and sets (is this item in the collection?), and dictionaries. For a
dictionary, in checks the keys, not the values.

Membership tests on strings are case-sensitive: "Py" in "python" is
False.
""",
        "terminology": {
            "compound assignment": "An operator such as += that updates a variable using its own current value.",
            "unpacking": "Assigning the items of a group of values to several variables at once.",
            "membership operator": "in or not in, which test whether a value is inside a collection.",
            "collection": "An object that holds several items, such as a string, list, tuple, set, or dictionary.",
            "key": "The label used to find a value in a dictionary.",
            "substring": "A smaller piece of text inside a larger string.",
        },
        "how_it_works": """
For score += 5, Python reads the current value of score, adds 5, and
stores the new value back in score. The variable ends up holding the
updated value.

For x, y = y, x, Python first builds the pair of values on the right
using the old values, then assigns them to x and y. Because the right
side is complete before assignment begins, nothing is lost.

For value in collection, Python looks through the collection. For a
list it compares the value against each item. For a string it looks for
the text as a continuous piece. For a dictionary it looks up the key,
which is fast.
""",
        "steps": [
            "Start with score = 10, then use score += 5 to make it 15.",
            "Use score -= 3 (12), score *= 2 (24), score //= 5 (4), score **= 2 (16), and score %= 5 (1).",
            "Assign two variables at once with x, y = 3, 7.",
            "Swap them with x, y = y, x so that x is 7 and y is 3.",
            "Make a list: fruits = [\"apple\", \"banana\", \"mango\"] and test \"banana\" in fruits (True).",
            "Test \"grape\" in fruits (False) and \"grape\" not in fruits (True).",
            "Test text: \"Py\" in \"Python\" is True, but \"Py\" in \"python\" is False.",
            "Make a dictionary and test \"name\" in student (True) and \"Asha\" in student (False).",
        ],
        "applications": [
            "Score counters, balances, and totals use += and -=.",
            "Swapping values is used when sorting.",
            "Checking whether a username is already taken.",
            "Checking whether a word appears in a sentence.",
            "Checking whether a dictionary has a key before reading it.",
        ],
        "example": """score = 10
score += 5
print(score)
score -= 3
print(score)
score *= 2
print(score)
score //= 5
print(score)
score **= 2
print(score)
score %= 5
print(score)

x, y = 3, 7
x, y = y, x
print(x, y)

fruits = ["apple", "banana", "mango"]
print("banana" in fruits)
print("grape" in fruits)
print("grape" not in fruits)

print("Py" in "Python")
print("Py" in "python")

student = {"name": "Asha", "age": 19}
print("name" in student)
print("Asha" in student)""",
        "code_explanation": [
            "score = 10: the starting value.",
            "score += 5: same as score = score + 5, so score becomes 15.",
            "score -= 3: score becomes 12.",
            "score *= 2: score becomes 24.",
            "score //= 5: floor division, so score becomes 4.",
            "score **= 2: score is squared, so it becomes 16.",
            "score %= 5: score becomes the remainder of 16 divided by 5, which is 1.",
            "x, y = 3, 7: assigns 3 to x and 7 to y in one line.",
            "x, y = y, x: swaps the values, so x is 7 and y is 3.",
            "\"banana\" in fruits: banana is one of the list items, so True.",
            "\"grape\" in fruits and \"grape\" not in fruits: grape is missing, so False and True.",
            "\"Py\" in \"Python\": the text appears at the start, so True; in \"python\" the capital P does not match, so False.",
            "\"name\" in student: name is a key, so True; \"Asha\" in student: Asha is a value, not a key, so False.",
        ],
        "output": """15
12
24
4
16
1
7 3
True
False
True
True
False
True
False""",
        "common_mistakes": [
            {
                "mistake": "Using a compound operator on a variable that does not exist yet: total += 5",
                "fix": "This raises NameError. Give total a starting value first: total = 0.",
            },
            {
                "mistake": "Writing =+ instead of +=: score =+ 5",
                "fix": "Python reads this as score = +5, so score is simply set to 5. The operator is +=.",
            },
            {
                "mistake": "Expecting in to search the values of a dictionary.",
                "fix": "in checks keys only. To search values use: \"Asha\" in student.values().",
            },
            {
                "mistake": "Forgetting that string membership is case-sensitive.",
                "fix": "Convert both sides first: \"py\" in \"Python\".lower().",
            },
        ],
        "exercise": "A bank balance starts at 100. Add 50, subtract 30, and print the balance. Then check whether \"admin\" is in the list roles = [\"student\", \"admin\"] and print the result.",
        "solution": """balance = 100
balance += 50
balance -= 30
print(balance)

roles = ["student", "admin"]
print("admin" in roles)""",
        "exercise_explanation": """
balance += 50 changes 100 to 150, and balance -= 30 changes 150 to 120,
which is printed. The membership test looks through the list roles for
the text \"admin\". It finds it, so the result is True. Using the compound
operators avoids writing balance = balance + 50 and keeps the code
shorter and clearer.
""",
        "practice_questions": [
            {"q": "What does x += 4 mean?",
             "a": "It means x = x + 4: add 4 to the current value of x and store the result in x."},
            {"q": "After a, b = 1, 2 and a, b = b, a, what are a and b?",
             "a": "a is 2 and b is 1. The values were swapped."},
            {"q": "What does 3 not in [1, 2, 3] return?",
             "a": "False. 3 is in the list, so not in is False."},
            {"q": "What does \"cat\" in \"concatenate\" return?",
             "a": "True. The text cat appears inside concatenate."},
            {"q": "For d = {\"a\": 1}, what are \"a\" in d and 1 in d?",
             "a": "\"a\" in d is True because a is a key. 1 in d is False because in checks keys, not values."},
        ],
        "takeaways": [
            "Compound operators such as += update a variable using its own value.",
            "x, y = y, x swaps two variables without a temporary variable.",
            "in and not in test membership in strings, lists, tuples, sets, and dictionaries.",
            "For dictionaries, in checks keys, not values.",
            "Membership tests on strings are case-sensitive.",
        ],
        "summary": "Compound assignment operators update a variable in one short step, and multiple assignment lets you set or swap several values at once. The in and not in operators test whether something is inside a collection, and for dictionaries they look at the keys.",
    },
}


PYTHON_LESSONS_BATCH3 = {

    "Conditional Statements": {
        "objectives": [
            "Write if, elif, and else statements with correct indentation.",
            "Explain that only the first true branch of an if/elif chain runs.",
            "Order elif conditions so that the right branch is chosen.",
            "Use a conditional expression for a simple two-way choice.",
        ],
        "prerequisites": [
            "Comparison Operators",
            "Logical Operators",
            "Python Syntax and Indentation",
        ],
        "explanation": """
A conditional statement lets a program choose what to do. Without it,
Python would run every line in order every time.

if condition:
    code that runs when the condition is True
elif other_condition:
    code that runs when the first was False and this one is True
else:
    code that runs when none of the conditions were True

The condition ends with a colon, and the code that belongs to it is
indented. Only if is required; elif and else are optional. You can use
as many elif parts as you need, but only one else, at the end.

Python tests the conditions from top to bottom and runs only the first
block whose condition is True. After that it skips the rest of the
chain. That is why the order of the conditions matters.

For a simple choice between two values you can use a conditional
expression: value_if_true if condition else value_if_false.
""",
        "terminology": {
            "condition": "An expression that is True or False, such as marks >= 40.",
            "branch": "One of the possible paths of code, such as the if block or the else block.",
            "block": "The indented lines of code that belong to an if, elif, or else.",
            "elif": "Short for else if: checked only when the earlier conditions were False.",
            "conditional expression": "A one-line choice written as a if condition else b.",
        },
        "how_it_works": """
Python evaluates the if condition first. If it is True, it runs the
indented block and then jumps past the whole chain. If it is False, it
moves to the first elif and repeats the test. If every condition is
False and there is an else, the else block runs. If there is no else,
nothing in the chain runs and the program simply continues.

Because the first True condition wins, conditions that overlap must be
ordered from most specific to least specific. Checking marks >= 40
before marks >= 90 would give every passing student the lowest grade.
""",
        "steps": [
            "Set marks = 72.",
            "Test marks >= 90: False, so move on.",
            "Test marks >= 75: False, so move on.",
            "Test marks >= 60: True, so print Grade C and skip the rest of the chain.",
            "Use the one-line form to set status to Pass, because 72 >= 40.",
            "Write a separate if with no else for temperature 35. The block runs because 35 > 30.",
            "Print Done. This line is not indented, so it always runs.",
        ],
        "applications": [
            "Awarding grades from marks.",
            "Deciding whether a login succeeds.",
            "Choosing a ticket price by age.",
            "Showing a warning when a value is too high or too low.",
        ],
        "example": """marks = 72

if marks >= 90:
    print("Grade A")
elif marks >= 75:
    print("Grade B")
elif marks >= 60:
    print("Grade C")
elif marks >= 40:
    print("Grade D")
else:
    print("Grade F")

status = "Pass" if marks >= 40 else "Fail"
print(status)

temperature = 35
if temperature > 30:
    print("It is hot")
print("Done")""",
        "code_explanation": [
            "marks = 72: the value the chain will test.",
            "if marks >= 90: the first test. It is False for 72.",
            "elif marks >= 75: tested next, also False.",
            "elif marks >= 60: True for 72, so print(\"Grade C\") runs and the remaining tests are skipped.",
            "else: would run only if every earlier condition were False.",
            "status = \"Pass\" if marks >= 40 else \"Fail\": a conditional expression that stores Pass.",
            "if temperature > 30: an if with no else. The block runs only when the condition is True.",
            "print(\"Done\"): not indented, so it runs whatever the result of the if.",
        ],
        "output": """Grade C
Pass
It is hot
Done""",
        "common_mistakes": [
            {
                "mistake": "Writing if marks = 40: with a single equals sign.",
                "fix": "Use == to compare: if marks == 40:.",
            },
            {
                "mistake": "Forgetting the colon at the end of the if, elif, or else line.",
                "fix": "Every if, elif, and else line must end with a colon, otherwise Python raises SyntaxError.",
            },
            {
                "mistake": "Ordering elif tests from lowest to highest: checking marks >= 40 first.",
                "fix": "A mark of 95 would match >= 40 first and get Grade D. Test the highest limit first.",
            },
            {
                "mistake": "Using separate if statements when only one branch should run.",
                "fix": "Separate ifs are all tested. Use elif so that Python stops after the first match.",
            },
        ],
        "exercise": "A cinema ticket costs 0 for under 5, 50 for ages 5 to 17, 100 for ages 18 to 59, and 60 for ages 60 and over. Set age = 65 and print the price in the form: Ticket price: 60",
        "solution": """age = 65

if age < 5:
    price = 0
elif age < 18:
    price = 50
elif age < 60:
    price = 100
else:
    price = 60

print("Ticket price:", price)""",
        "exercise_explanation": """
The tests move upward through the age groups. Because the chain stops at
the first True condition, each elif does not need to repeat the lower
limit: if age is not below 5 and is below 18, it must be 5 to 17. For
age 65 the first three tests are False, so else runs and price becomes 60.
""",
        "practice_questions": [
            {"q": "What happens if no condition in an if/elif chain is True and there is no else?",
             "a": "Nothing in the chain runs and the program continues with the next line after it."},
            {"q": "How many blocks of an if/elif/else chain can run in one pass?",
             "a": "At most one: the first block whose condition is True, or the else block."},
            {"q": "What does print(\"yes\" if 3 > 2 else \"no\") show?",
             "a": "yes, because 3 > 2 is True."},
            {"q": "Why does this print Grade D for 95: if m >= 40: D, elif m >= 90: A?",
             "a": "The first condition m >= 40 is True, so the chain stops there. The tests are in the wrong order."},
            {"q": "Is else required?",
             "a": "No. An if can stand alone, and elif and else are optional."},
        ],
        "takeaways": [
            "if, elif, and else let a program choose between paths.",
            "Python runs only the first block whose condition is True.",
            "Put the most specific condition first.",
            "Each condition line ends with a colon and its block is indented.",
            "A conditional expression handles a simple two-way choice in one line.",
        ],
        "summary": "Conditional statements choose which code runs based on conditions. Python checks them from top to bottom and runs only the first true branch, so order matters. Use a conditional expression for quick two-way choices.",
    },

    "Nested If Statements": {
        "objectives": [
            "Place one if statement inside another.",
            "Follow the indentation levels to see which block belongs to which condition.",
            "Rewrite a nested if as a single condition with and.",
            "Decide when nesting is clearer than combining conditions.",
        ],
        "prerequisites": [
            "Conditional Statements",
            "Logical Operators",
        ],
        "explanation": """
A nested if is an if statement placed inside the block of another if,
elif, or else. The inner condition is only tested when the outer
condition has already been True.

Nesting is useful when a second question only makes sense after the
first answer. For example, there is no point asking whether someone has
a ticket until you know they are old enough to enter.

Each level of nesting is indented four more spaces. The indentation is
how Python knows which else belongs to which if.

Many nested ifs can be flattened into one condition with and. For
example, age >= 18 and has_ticket does the same job as two nested ifs
when you do not need a different message for each failure. Use nesting
when each failure needs its own response. Use and when one response is
enough. Avoid going more than two or three levels deep, because deeply
nested code is hard to read.
""",
        "terminology": {
            "nested": "Placed inside another structure of the same kind.",
            "indentation level": "How far a line is indented. Each level shows one more level of nesting.",
            "outer condition": "The condition of the enclosing if.",
            "inner condition": "The condition of the if placed inside the outer block.",
            "guard": "An outer check that makes sure it is safe or sensible to run the inner check.",
        },
        "how_it_works": """
Python tests the outer condition first. If it is False, the whole inner
block is skipped, including any inner if and else. If it is True,
Python runs the block from the top, reaches the inner if, and tests
that condition as a separate decision. An else is paired with the if at
the same indentation level.
""",
        "steps": [
            "Set age = 20 and has_ticket = True.",
            "Test the outer condition age >= 18. It is True, so enter its block.",
            "Test the inner condition has_ticket. It is True, so print Entry allowed.",
            "If has_ticket were False, the inner else would print Buy a ticket.",
            "If age were under 18, the outer else would print Adults only, and has_ticket would never be tested.",
            "Rewrite the same check with and when only a single message is needed.",
        ],
        "applications": [
            "ATM programs: check the PIN first, then check the balance.",
            "Websites: check that the user is logged in before checking their role.",
            "Games: check that the player has a key before checking which door.",
            "Form validation: check that a field exists before checking its length.",
        ],
        "example": """age = 20
has_ticket = True

if age >= 18:
    if has_ticket:
        print("Entry allowed")
    else:
        print("Buy a ticket")
else:
    print("Adults only")

# The same check using and (one message for any failure)
if age >= 18 and has_ticket:
    print("Entry allowed")""",
        "code_explanation": [
            "age = 20 and has_ticket = True: the two facts to test.",
            "if age >= 18: the outer check. It is True, so Python enters the block.",
            "if has_ticket: the inner check, only reached when the person is an adult.",
            "print(\"Entry allowed\"): runs because both checks passed.",
            "else (inner): would handle an adult without a ticket.",
            "else (outer): would handle anyone under 18. It lines up with the outer if.",
            "if age >= 18 and has_ticket: the flattened version, shorter but with only one result for any failure.",
        ],
        "output": """Entry allowed
Entry allowed""",
        "common_mistakes": [
            {
                "mistake": "Wrong indentation, so an else is paired with the wrong if.",
                "fix": "An else belongs to the if at the same indentation. Line them up carefully.",
            },
            {
                "mistake": "Nesting too deeply, four or five levels.",
                "fix": "Combine conditions with and, or check the failure cases first and stop early.",
            },
            {
                "mistake": "Testing the inner condition before the outer one makes sense, such as checking len(name) before knowing name exists.",
                "fix": "Use the outer condition as a guard and put the dependent check inside it.",
            },
        ],
        "exercise": "A cash machine has balance = 500, amount = 200, and pin_ok = True. If the PIN is wrong print Wrong PIN. If the PIN is right but the amount is more than the balance, print Insufficient funds. Otherwise print Withdrawn and the amount, subtract it from the balance, and print the new balance.",
        "solution": """balance = 500
amount = 200
pin_ok = True

if pin_ok:
    if amount <= balance:
        print("Withdrawn", amount)
        balance -= amount
        print("Balance:", balance)
    else:
        print("Insufficient funds")
else:
    print("Wrong PIN")""",
        "exercise_explanation": """
The outer if checks the PIN, because a wrong PIN should stop everything.
Only then does the inner if compare the amount with the balance. Each
failure has its own message, which is why nesting is a good choice here
rather than a single and. For 200 and a balance of 500, the withdrawal
is allowed, so the balance becomes 300.
""",
        "practice_questions": [
            {"q": "When is an inner if tested?",
             "a": "Only when the outer condition is True and Python has entered the outer block."},
            {"q": "How does Python know which if an else belongs to?",
             "a": "By indentation: the else belongs to the if at the same indentation level."},
            {"q": "Rewrite if a: if b: print(1) as one if.",
             "a": "if a and b: print(1)"},
            {"q": "When is nesting better than combining with and?",
             "a": "When each failed check needs its own different response."},
            {"q": "What happens to the inner else if the outer condition is False?",
             "a": "It is skipped with the whole inner block, because that block never runs."},
        ],
        "takeaways": [
            "A nested if is an if inside another if block.",
            "The inner test runs only when the outer test is True.",
            "Indentation shows which else belongs to which if.",
            "Use and to flatten when one result is enough.",
            "Keep nesting shallow for readable code.",
        ],
        "summary": "Nested ifs ask a second question only after the first answer is yes. Indentation decides which else pairs with which if. Flatten with and when separate responses are not needed, and avoid deep nesting.",
    },

    "For Loops": {
        "objectives": [
            "Write a for loop that visits each item of a list or string.",
            "Explain what the loop variable is and how it changes.",
            "Use a loop to calculate a total.",
            "Predict what the loop variable holds after the loop ends.",
        ],
        "prerequisites": [
            "Python Data Types",
            "Conditional Statements",
            "Python Syntax and Indentation",
        ],
        "explanation": """
A loop repeats a block of code. A for loop repeats it once for each item
in a sequence, such as a list, a string, or a tuple.

for item in sequence:
    code that uses item

The name after for is the loop variable. On each pass Python sets it to
the next item and runs the indented block. When the items run out, the
loop ends and the program continues with the next unindented line.

Looping over a string visits one character at a time. Looping over a
list visits each element in order.

A for loop is the right tool when you know what you want to loop over.
It is how you total up numbers, search a list, or apply the same action
to many items without copying code.

The loop variable is an ordinary variable. After the loop it still
exists and holds the last item.
""",
        "terminology": {
            "loop": "Code that repeats.",
            "iteration": "One pass through the loop body.",
            "iterable": "Something you can loop over, such as a list or a string.",
            "loop variable": "The variable that takes each item in turn.",
            "loop body": "The indented block that runs on every iteration.",
            "accumulator": "A variable, such as total, that collects a result as the loop runs.",
        },
        "how_it_works": """
Python asks the sequence for its first item, stores it in the loop
variable, and runs the body. It then asks for the next item and runs the
body again. This continues until there are no more items. If the
sequence is empty, the body never runs.

For a total, you create the accumulator before the loop, usually as 0,
and update it inside the loop. Creating it inside the loop would reset
it to 0 on every pass.
""",
        "steps": [
            "Loop over [\"apple\", \"banana\", \"mango\"] with the variable fruit and print each one.",
            "Loop over the string \"Hi!\" with the variable letter. It visits H, i, and ! in turn.",
            "Set total = 0 before a loop over [3, 6, 9].",
            "Inside the loop write total += n, so total becomes 3, then 9, then 18.",
            "Print the total after the loop, not inside it, so it prints once.",
            "Print fruit after the first loop to see that it still holds mango.",
        ],
        "applications": [
            "Adding up the prices in a shopping basket.",
            "Printing every name in a class list.",
            "Counting how many marks are above the pass mark.",
            "Processing every line of a file.",
        ],
        "example": """for fruit in ["apple", "banana", "mango"]:
    print(fruit)

for letter in "Hi!":
    print(letter)

total = 0
for n in [3, 6, 9]:
    total += n
print("Total:", total)

print(fruit)""",
        "code_explanation": [
            "for fruit in [...]: loop three times, with fruit set to each item in turn.",
            "print(fruit): the loop body, indented, runs once per item.",
            "for letter in \"Hi!\": a string is iterable, so letter becomes H, then i, then !.",
            "total = 0: the accumulator, created once before the loop.",
            "for n in [3, 6, 9]: n becomes 3, then 6, then 9.",
            "total += n: adds the current number to the running total.",
            "print(\"Total:\", total): not indented, so it runs once after the loop ends.",
            "print(fruit): fruit still exists and holds the last item, mango.",
        ],
        "output": """apple
banana
mango
H
i
!
Total: 18
mango""",
        "common_mistakes": [
            {
                "mistake": "Forgetting the colon after the for line.",
                "fix": "Write for item in items: with the colon at the end.",
            },
            {
                "mistake": "Setting total = 0 inside the loop.",
                "fix": "That resets it on every pass. Set the accumulator once before the loop.",
            },
            {
                "mistake": "Indenting the final print under the loop and getting repeated output.",
                "fix": "Unindent the line so it runs once after the loop finishes.",
            },
            {
                "mistake": "Changing a list while looping over it.",
                "fix": "Removing items from a list during its own loop skips items. Loop over a copy: for x in items[:].",
            },
        ],
        "exercise": "Loop over the list [2, 4, 6]. Print the square of each number, and after the loop print the sum of the squares.",
        "solution": """total = 0

for n in [2, 4, 6]:
    square = n * n
    print(square)
    total += square

print("Sum of squares:", total)""",
        "exercise_explanation": """
Each pass sets n to the next number. The body calculates n * n, prints
it, and adds it to total. The squares are 4, 16, and 36, so the total is
56. The final print is not indented, so it runs once, after the loop.
""",
        "practice_questions": [
            {"q": "How many times does for x in [5, 6, 7]: run its body?",
             "a": "Three times, once for each item."},
            {"q": "What does for c in \"cat\": print(c) print?",
             "a": "c, a, and t, each on its own line."},
            {"q": "Why should total = 0 be written before the loop?",
             "a": "So it is set once. Inside the loop it would reset to 0 on every iteration."},
            {"q": "What happens when a for loop is given an empty list?",
             "a": "The body never runs and the program continues after the loop."},
            {"q": "What value does the loop variable hold after the loop?",
             "a": "The last item that was processed."},
        ],
        "takeaways": [
            "A for loop runs its body once for each item in a sequence.",
            "The loop variable takes the next item on every pass.",
            "Create accumulators before the loop.",
            "Indentation decides what is inside the loop.",
            "Strings, lists, and tuples can all be looped over.",
        ],
        "summary": "A for loop repeats code for every item in a sequence, with the loop variable holding the current item. Start accumulators before the loop, keep the body indented, and print final results after the loop.",
    },

    "While Loops": {
        "objectives": [
            "Write a while loop with a condition that eventually becomes False.",
            "Update a counter inside the loop.",
            "Spot and fix an infinite loop.",
            "Choose between a for loop and a while loop.",
        ],
        "prerequisites": [
            "For Loops",
            "Comparison Operators",
            "Assignment and Membership Operators",
        ],
        "explanation": """
A while loop repeats its body for as long as a condition is True.

while condition:
    body

Python tests the condition before every pass. If it is True the body
runs, and then the condition is tested again. When it is False the loop
ends. If the condition is False at the very start, the body never runs.

Use a while loop when you do not know in advance how many times to
repeat, for example, doubling a value until it is large enough.

The body must change something that the condition depends on. If it
does not, the condition stays True forever and the program never stops.
That is an infinite loop. If you create one by accident, press Ctrl+C in
the terminal to stop it.

Use a for loop when you have a sequence to go through. Use a while
loop when the repeat depends on a condition.
""",
        "terminology": {
            "while loop": "A loop that repeats as long as its condition is True.",
            "counter": "A variable that counts how many times something has happened.",
            "infinite loop": "A loop whose condition never becomes False.",
            "loop condition": "The expression tested before each pass.",
            "sentinel": "A special value that tells a loop to stop.",
        },
        "how_it_works": """
Before each pass, Python evaluates the condition. True means run the
body. False means skip to the first line after the loop. Nothing changes
the condition automatically, so you must update the variables inside the
body. A typical while loop has three parts: set a starting value, test
it in the condition, and change it inside the body.
""",
        "steps": [
            "Set count = 1.",
            "The condition count <= 3 is True, so print Count: 1 and add 1 to count.",
            "Repeat for 2 and 3. When count becomes 4, the condition is False and the loop ends.",
            "Print Finished once, after the loop.",
            "Now use a total: start total = 0 and n = 1, and add n to total until total reaches 10.",
            "The totals are 1, 3, 6, and 10, so the loop stops with total 10 and n 5.",
        ],
        "applications": [
            "Asking a user to try again until the answer is valid.",
            "Games that run until the player loses.",
            "Repeating until a calculation is accurate enough.",
            "Waiting for something to happen, such as a file to appear.",
        ],
        "example": """count = 1
while count <= 3:
    print("Count:", count)
    count += 1
print("Finished")

total = 0
n = 1
while total < 10:
    total += n
    n += 1
print("Total:", total, "n:", n)""",
        "code_explanation": [
            "count = 1: the starting value of the counter.",
            "while count <= 3: the condition, tested before every pass.",
            "print(\"Count:\", count): the body shows the current count.",
            "count += 1: updates the counter, so the condition will eventually be False.",
            "print(\"Finished\"): not indented, so it runs once after the loop.",
            "total = 0 and n = 1: starting values for a second loop.",
            "while total < 10: keep going until the total reaches 10 or more.",
            "total += n and n += 1: add the next number and move on to it.",
            "print(\"Total:\", total, \"n:\", n): shows total 10 and n 5 after the loop ends.",
        ],
        "output": """Count: 1
Count: 2
Count: 3
Finished
Total: 10 n: 5""",
        "common_mistakes": [
            {
                "mistake": "Forgetting to update the counter, so while count <= 3 never stops.",
                "fix": "Add count += 1 inside the body. Stop a running infinite loop with Ctrl+C.",
            },
            {
                "mistake": "Starting with a value that makes the condition False.",
                "fix": "The body never runs. Check your starting value against the condition.",
            },
            {
                "mistake": "Using the wrong comparison, such as < instead of <=, and getting one pass too few.",
                "fix": "Trace the loop by hand with the first and last values.",
            },
            {
                "mistake": "Using = instead of == in a condition.",
                "fix": "Use == to compare, as in while answer == \"yes\".",
            },
        ],
        "exercise": "Start with value = 5 and steps = 0. While value is 100 or less, double the value and add 1 to steps. Print the final value and the number of steps.",
        "solution": """value = 5
steps = 0

while value <= 100:
    value *= 2
    steps += 1

print(value, steps)""",
        "exercise_explanation": """
The value goes 5, 10, 20, 40, 80, 160. After five doublings it is 160,
which is more than 100, so the condition is False and the loop ends. The
steps counter has increased once per doubling, so it is 5. This is a
good case for while, because we do not know the number of passes
beforehand.
""",
        "practice_questions": [
            {"q": "When does a while loop stop?",
             "a": "When its condition becomes False."},
            {"q": "What is an infinite loop?",
             "a": "A loop whose condition never becomes False, so it never stops."},
            {"q": "How do you stop an infinite loop in the terminal?",
             "a": "Press Ctrl+C."},
            {"q": "How many times does n = 0, while n < 3: n += 1 run its body?",
             "a": "Three times: n goes from 0 to 1, 2, and then 3, when the condition is False."},
            {"q": "When would you choose while over for?",
             "a": "When you do not know the number of repeats in advance and the repeat depends on a condition."},
        ],
        "takeaways": [
            "A while loop repeats while its condition is True.",
            "Set a start value, test it, and change it inside the loop.",
            "If nothing changes the condition, you get an infinite loop.",
            "If the condition is False at the start, the body never runs.",
            "Use for with sequences and while with conditions.",
        ],
        "summary": "A while loop repeats as long as its condition holds. Make sure the body changes something the condition checks, or the loop never ends. Choose while when the number of repeats is not known in advance.",
    },

    "Break, Continue and Pass": {
        "objectives": [
            "Use break to leave a loop early.",
            "Use continue to skip the rest of one iteration.",
            "Use pass as a placeholder for empty code.",
            "Write a while True loop that ends with break.",
        ],
        "prerequisites": [
            "For Loops",
            "While Loops",
            "Conditional Statements",
        ],
        "explanation": """
These three statements give you finer control over loops and blocks.

break ends the loop immediately. The program continues with the first
line after the loop.

continue skips the rest of the current iteration and goes straight to
the next one. In a while loop it goes back to the condition test.

pass does nothing. Python needs at least one statement in every block,
so pass is a placeholder when you have not written the code yet, or
when you deliberately want nothing to happen.

break and continue are almost always placed inside an if, so that they
happen only for certain items.

A while True loop repeats forever by design. It is a common pattern
when the stopping point is somewhere in the middle of the loop: you put
a break inside an if.
""",
        "terminology": {
            "break": "A statement that exits the nearest enclosing loop at once.",
            "continue": "A statement that skips to the next iteration of the loop.",
            "pass": "A statement that does nothing. It is a placeholder.",
            "placeholder": "Temporary code that keeps the program valid until the real code is written.",
            "early exit": "Leaving a loop before all items have been processed.",
        },
        "how_it_works": """
When Python reaches break inside a loop, it abandons the loop completely
and runs the next line after it. When it reaches continue, it abandons
only the current pass: a for loop moves to the next item, and a while
loop jumps back to test its condition. Neither statement affects loops
outside the one they are in. pass has no effect at all.
""",
        "steps": [
            "Take numbers = [3, 8, -1, 5, 12] and loop over it.",
            "If n < 0, print a message and break. The loop prints 3 and 8, then stops at -1.",
            "Loop again. If n % 2 == 0, use continue to skip even numbers.",
            "Only the odd numbers reach the print line: 3, -1, and 5.",
            "Define a function todo() whose body is just pass, so the code is valid.",
            "Write while True with a counter. When count is 3, break. It prints 1 and 2.",
        ],
        "applications": [
            "Stopping a search as soon as the item is found.",
            "Skipping invalid or blank lines in a file.",
            "Menu programs that run until the user chooses Quit.",
            "Leaving empty functions or classes in a draft program.",
        ],
        "example": """numbers = [3, 8, -1, 5, 12]

for n in numbers:
    if n < 0:
        print("Negative found, stopping")
        break
    print(n)

for n in numbers:
    if n % 2 == 0:
        continue
    print("odd:", n)

def todo():
    pass

count = 0
while True:
    count += 1
    if count == 3:
        break
    print("loop", count)""",
        "code_explanation": [
            "numbers = [...]: the data used by the first two loops.",
            "if n < 0: print(...) and break: when -1 is reached, leave the loop completely.",
            "print(n): reached only for 3 and 8, before the break.",
            "if n % 2 == 0: continue: for even numbers, skip the rest of this pass.",
            "print(\"odd:\", n): reached only for odd numbers, which are 3, -1, and 5.",
            "def todo(): pass: a valid function that does nothing yet.",
            "while True: a loop with no natural end.",
            "if count == 3: break: the exit condition that ends the loop when count is 3.",
            "print(\"loop\", count): prints for count 1 and 2 only.",
        ],
        "output": """3
8
Negative found, stopping
odd: 3
odd: -1
odd: 5
loop 1
loop 2""",
        "common_mistakes": [
            {
                "mistake": "Putting statements after break or continue in the same block and expecting them to run.",
                "fix": "Code after break or continue in the same block never runs. Place it before them.",
            },
            {
                "mistake": "Using continue in a while loop before updating the counter, causing an infinite loop.",
                "fix": "Update the counter before the continue, or the same value is tested forever.",
            },
            {
                "mistake": "Expecting break to leave all nested loops.",
                "fix": "break only leaves the loop it is directly inside. Use a flag variable or a function with return.",
            },
            {
                "mistake": "Leaving a block empty and getting an IndentationError.",
                "fix": "Add pass so the block contains a statement.",
            },
        ],
        "exercise": "Loop through the list [\"a\", \"b\", \"stop\", \"c\"]. Print each item, but leave the loop when you reach \"stop\" without printing it.",
        "solution": """items = ["a", "b", "stop", "c"]

for item in items:
    if item == "stop":
        break
    print(item)""",
        "exercise_explanation": """
The if comes before the print, so when the item is stop the loop ends
before it is printed. Items a and b pass the test and are printed. The
item c is never reached, because break has already left the loop.
""",
        "practice_questions": [
            {"q": "What does break do?",
             "a": "It leaves the loop immediately."},
            {"q": "What does continue do?",
             "a": "It skips the rest of the current iteration and moves to the next one."},
            {"q": "Why is pass needed?",
             "a": "A block cannot be empty in Python. pass is a statement that does nothing, so the block is valid."},
            {"q": "How many numbers print: for n in [1, 2, 3, 4]: if n == 3: break; print(n)?",
             "a": "Two: 1 and 2. The loop stops when n is 3."},
            {"q": "In a nested loop, which loop does break leave?",
             "a": "Only the innermost loop that contains the break."},
        ],
        "takeaways": [
            "break exits a loop; continue skips to the next iteration.",
            "pass is a do-nothing placeholder that keeps code valid.",
            "break and continue are normally inside an if.",
            "while True with a break is a common pattern.",
            "break affects only the loop it is directly inside.",
        ],
        "summary": "break leaves a loop early, continue skips one pass, and pass fills an empty block. Use them inside if statements to control loops precisely, and remember they only affect the nearest loop.",
    },
}


PYTHON_LESSONS_BATCH4 = {

    "The range() Function": {
        "objectives": [
            "Create number sequences with range(stop), range(start, stop), and range(start, stop, step).",
            "Explain why the stop value is not included.",
            "Count backwards with a negative step.",
            "Use range() with a for loop to repeat code a set number of times.",
        ],
        "prerequisites": [
            "For Loops",
            "Arithmetic Operators",
        ],
        "explanation": """
range() produces a sequence of whole numbers, and it is most often used
with a for loop to repeat something a fixed number of times.

range(stop) counts from 0 up to, but not including, stop.
range(start, stop) counts from start up to, but not including, stop.
range(start, stop, step) moves by step each time.

The stop value is never included. range(5) gives 0, 1, 2, 3, 4: five
numbers, starting at 0. This matches how list positions work, which is
why range(len(items)) gives every valid index.

A negative step counts backwards: range(5, 0, -1) gives 5, 4, 3, 2, 1.
The start must be larger than the stop for this to produce anything.

range() does not build the whole list in memory. It creates numbers as
they are needed. To see them as a list, wrap it in list().
""",
        "terminology": {
            "range": "A built-in type that represents a sequence of whole numbers.",
            "start": "The first number in the sequence. The default is 0.",
            "stop": "The number where the sequence ends. It is not included.",
            "step": "The amount added each time. The default is 1.",
            "half-open interval": "A range that includes its start but not its end.",
        },
        "how_it_works": """
Python starts at the start value and keeps adding the step. It stops as
soon as the next number would reach the stop value (or go past it, for a
negative step). With a for loop, each number becomes the loop variable in
turn. If the start is already beyond the stop for the given direction,
the sequence is empty and the loop body never runs.
""",
        "steps": [
            "list(range(5)) gives [0, 1, 2, 3, 4].",
            "list(range(2, 8)) starts at 2 and stops before 8: [2, 3, 4, 5, 6, 7].",
            "list(range(0, 10, 2)) adds 2 each time: [0, 2, 4, 6, 8].",
            "list(range(5, 0, -1)) counts down: [5, 4, 3, 2, 1].",
            "Use for i in range(1, 11) and add i to a total to add the numbers 1 to 10 (55).",
            "Use for i in range(3) to repeat a print three times with i as 0, 1, 2.",
        ],
        "applications": [
            "Repeating an action a fixed number of times.",
            "Printing multiplication tables.",
            "Stepping through list positions with range(len(items)).",
            "Countdown timers.",
        ],
        "example": """print(list(range(5)))
print(list(range(2, 8)))
print(list(range(0, 10, 2)))
print(list(range(5, 0, -1)))

total = 0
for i in range(1, 11):
    total += i
print(total)

for i in range(3):
    print("Hello", i)""",
        "code_explanation": [
            "list(range(5)): range makes 0 to 4 and list() turns it into a list so it can be printed.",
            "range(2, 8): starts at 2 and stops before 8.",
            "range(0, 10, 2): the third value is the step, so the numbers go up by 2.",
            "range(5, 0, -1): a negative step counts down, and 0 is not included.",
            "for i in range(1, 11): i takes the values 1 to 10.",
            "total += i: adds each number, giving 55.",
            "for i in range(3): runs the body three times with i as 0, 1, and 2.",
        ],
        "output": """[0, 1, 2, 3, 4]
[2, 3, 4, 5, 6, 7]
[0, 2, 4, 6, 8]
[5, 4, 3, 2, 1]
55
Hello 0
Hello 1
Hello 2""",
        "common_mistakes": [
            {
                "mistake": "Expecting range(1, 10) to include 10.",
                "fix": "The stop value is excluded. Use range(1, 11) to include 10.",
            },
            {
                "mistake": "Counting down with range(5, 0) and getting nothing.",
                "fix": "A positive step cannot go down. Use range(5, 0, -1).",
            },
            {
                "mistake": "Using a decimal step such as range(0, 1, 0.1).",
                "fix": "range() only accepts whole numbers. Use a loop with a counter and divide, for example i / 10.",
            },
            {
                "mistake": "Printing range(5) and expecting a list.",
                "fix": "It prints range(0, 5). Wrap it in list() to see the numbers.",
            },
        ],
        "exercise": "Use a for loop with range() to print the multiplication table of 7 from 7 x 1 to 7 x 5, in the form: 7 x 1 = 7",
        "solution": """for i in range(1, 6):
    print(7, "x", i, "=", 7 * i)""",
        "exercise_explanation": """
The table needs i to go from 1 to 5, so range(1, 6) is used, because the
stop value 6 is excluded. print() receives five values separated by
commas, and joins them with spaces. The last value, 7 * i, is worked out
on each pass.
""",
        "practice_questions": [
            {"q": "What numbers does range(4) produce?",
             "a": "0, 1, 2, and 3."},
            {"q": "What does list(range(3, 7)) give?",
             "a": "[3, 4, 5, 6]"},
            {"q": "How do you count from 10 down to 1?",
             "a": "range(10, 0, -1)"},
            {"q": "Which expression gives every valid index of a list called items?",
             "a": "range(len(items))"},
            {"q": "What is the default step of range()?",
             "a": "1"},
        ],
        "takeaways": [
            "range(stop), range(start, stop), and range(start, stop, step) create number sequences.",
            "The stop value is never included.",
            "A negative step counts backwards.",
            "range() only works with whole numbers.",
            "Use list(range(...)) to see the numbers.",
        ],
        "summary": "range() generates whole-number sequences, and its stop value is excluded. Combine it with for to repeat code, count down with a negative step, and remember it never produces decimals.",
    },

    "Strings and String Indexing": {
        "objectives": [
            "Describe a string as an ordered sequence of characters.",
            "Read single characters with positive and negative indexes.",
            "Find the length of a string with len().",
            "Explain why a string cannot be changed in place.",
        ],
        "prerequisites": [
            "Python Data Types",
            "Variables and Naming Rules",
            "For Loops",
        ],
        "explanation": """
A string is a sequence of characters: letters, digits, spaces, and
symbols. Each character has a position called an index.

Indexing starts at 0 from the left. In "Python", P is at index 0, y at
1, t at 2, h at 3, o at 4, and n at 5. Negative indexes count from the
right: -1 is the last character, -2 is the one before it, and so on.

The expression text[i] gives the character at index i. len(text) gives
the number of characters. The last valid positive index is always
len(text) - 1, and asking for an index beyond it causes an IndexError.

Strings are immutable: once created they cannot be changed. You can
read word[0], but word[0] = "J" causes a TypeError. To get a changed
string you build a new one, and assign it to a variable.

Spaces and punctuation count as characters, so len("a b") is 3.
""",
        "terminology": {
            "index": "The position number of a character, starting at 0.",
            "negative index": "A position counted from the end, where -1 is the last character.",
            "len()": "A built-in function that returns the number of items in a sequence.",
            "immutable": "Not changeable after it has been created.",
            "IndexError": "The error raised when an index is outside the string.",
            "character": "A single letter, digit, space, or symbol in a string.",
        },
        "how_it_works": """
Python stores the characters of a string in order. For text[i] it jumps
to position i and returns a new one-character string. A negative index
-k is treated as len(text) - k. If the position does not exist, Python
raises IndexError. Because strings cannot change, operations that seem
to modify a string actually create a new string.
""",
        "steps": [
            "Set word = \"Python\".",
            "word[0] is the first character, P.",
            "word[5] is the sixth and last character, n.",
            "word[-1] is also n, and word[-6] is P.",
            "len(word) is 6, so the last valid index is 5.",
            "word[len(word) - 1] gives the last character without using a negative index.",
        ],
        "applications": [
            "Getting the first letter of a name for initials.",
            "Checking the last character of a file name or a sentence.",
            "Validating the format of a code or an ID number.",
            "Reading a text one character at a time.",
        ],
        "example": """word = "Python"

print(word[0])
print(word[5])
print(word[-1])
print(word[-6])
print(len(word))
print(word[len(word) - 1])""",
        "code_explanation": [
            "word = \"Python\": a string of 6 characters, indexed 0 to 5.",
            "word[0]: the first character, P.",
            "word[5]: the character at index 5, n.",
            "word[-1]: counts from the end, so n.",
            "word[-6]: the sixth from the end, which is the first character, P.",
            "len(word): returns the number of characters, 6.",
            "word[len(word) - 1]: 6 - 1 is 5, so it returns n.",
        ],
        "output": """P
n
n
P
6
n""",
        "common_mistakes": [
            {
                "mistake": "Using word[6] on a six-character string.",
                "fix": "The last valid index is 5. Use word[5] or word[-1].",
            },
            {
                "mistake": "Thinking the first character is at index 1.",
                "fix": "Indexes start at 0. The first character is word[0].",
            },
            {
                "mistake": "Trying to change a character: word[0] = \"J\"",
                "fix": "Strings are immutable. Build a new string, for example new_word = \"J\" + \"ython\".",
            },
            {
                "mistake": "Forgetting that spaces count as characters.",
                "fix": "len(\"a b\") is 3. Remove spaces first with replace(\" \", \"\") if you need to ignore them.",
            },
        ],
        "exercise": "For course = \"Computer\", print the first letter, the last letter, the third letter, and the length of the string.",
        "solution": """course = "Computer"

print(course[0])
print(course[-1])
print(course[2])
print(len(course))""",
        "exercise_explanation": """
The first letter is at index 0 (C). The last letter is easiest with the
negative index -1 (r). The third letter is at index 2, because counting
starts at 0 (m). len(course) counts the 8 characters.
""",
        "practice_questions": [
            {"q": "What is \"Hello\"[1]?",
             "a": "e. Index 0 is H and index 1 is e."},
            {"q": "What is the last valid index of a 10-character string?",
             "a": "9, or -1 counting from the end."},
            {"q": "What is len(\"AI Tora\")?",
             "a": "7. The space is counted as a character."},
            {"q": "What happens with \"cat\"[3]?",
             "a": "IndexError, because the valid indexes are 0, 1, and 2."},
            {"q": "Why does s[0] = \"X\" fail?",
             "a": "Strings are immutable, so their characters cannot be changed."},
        ],
        "takeaways": [
            "Characters in a string have indexes starting at 0.",
            "Negative indexes count from the end; -1 is the last character.",
            "len() gives the number of characters, including spaces.",
            "The last valid index is len(text) - 1.",
            "Strings are immutable, so you build new strings instead of editing.",
        ],
        "summary": "A string is an ordered sequence of characters with indexes from 0, or from -1 at the end. Use len() for its size, avoid indexes beyond the end, and remember that strings cannot be changed in place.",
    },

    "String Slicing": {
        "objectives": [
            "Extract part of a string with text[start:stop].",
            "Leave out start or stop to slice from the beginning or to the end.",
            "Use a step, including -1 to reverse a string.",
            "Use slicing to build a changed copy of a string.",
        ],
        "prerequisites": [
            "Strings and String Indexing",
            "The range() Function",
        ],
        "explanation": """
Slicing takes a piece of a string, using the form text[start:stop:step].

start is the index where the slice begins and is included.
stop is the index where it ends and is not included.
step is how far to move each time. The default is 1.

If you leave start out, the slice begins at the start of the string. If
you leave stop out, it runs to the end. text[:3] is the first three
characters and text[-3:] is the last three.

A negative step goes backwards, so text[::-1] reverses the whole string.

Unlike indexing, slicing never raises an error for out-of-range values:
Python simply stops at the end of the string.

Slicing always returns a new string and leaves the original unchanged.
This is how you make an edited version of a string, such as replacing the
first letter: "J" + word[1:].
""",
        "terminology": {
            "slice": "A part of a sequence taken with [start:stop:step].",
            "start": "The first index of the slice, included.",
            "stop": "The index where the slice ends, not included.",
            "step": "The gap between the characters taken.",
            "substring": "A smaller string taken from inside a larger one.",
            "reverse": "To put the characters in the opposite order.",
        },
        "how_it_works": """
Python begins at start and collects characters, moving by step, until it
would reach stop. It then returns them joined as a new string. When start
or stop is omitted, Python uses the beginning or the end, depending on
the direction of the step. A negative index inside a slice is measured
from the end, in the same way as in plain indexing.
""",
        "steps": [
            "Set word = \"Programming\". Its indexes are P0 r1 o2 g3 r4 a5 m6 m7 i8 n9 g10.",
            "word[0:3] takes indexes 0, 1, and 2: Pro.",
            "word[3:] takes everything from index 3 onward: gramming.",
            "word[-3:] takes the last three characters: ing.",
            "word[::2] takes every second character: Pormig.",
            "word[2:8:2] takes indexes 2, 4, and 6: orm.",
            "word[::-1] reads from the end to the start: gnimmargorP.",
            "\"J\" + word[1:] builds a new string with a different first letter.",
        ],
        "applications": [
            "Getting a file extension from the end of a name.",
            "Extracting a year, month, or day from a date string.",
            "Taking the first few characters as a preview.",
            "Reversing a string to test whether it is a palindrome.",
        ],
        "example": """word = "Programming"

print(word[0:3])
print(word[3:])
print(word[:3])
print(word[-3:])
print(word[::2])
print(word[2:8:2])
print(word[::-1])
print("J" + word[1:])""",
        "code_explanation": [
            "word[0:3]: starts at 0 and stops before 3, giving Pro.",
            "word[3:]: no stop, so it runs to the end: gramming.",
            "word[:3]: no start, so it begins at the start: Pro.",
            "word[-3:]: the last three characters, ing.",
            "word[::2]: the step 2 takes every second character, giving Pormig.",
            "word[2:8:2]: from index 2 to before 8, two at a time: o, r, m.",
            "word[::-1]: a negative step reads backwards, so the string is reversed.",
            "\"J\" + word[1:]: joins J to everything after the first character, making a new string.",
        ],
        "output": """Pro
gramming
Pro
ing
Pormig
orm
gnimmargorP
Jrogramming""",
        "common_mistakes": [
            {
                "mistake": "Expecting the stop index to be included: word[0:3] to give four characters.",
                "fix": "The stop index is excluded, so word[0:3] has three characters.",
            },
            {
                "mistake": "Confusing indexing and slicing: word[3] and word[3:].",
                "fix": "word[3] is one character; word[3:] is everything from index 3 onward.",
            },
            {
                "mistake": "Using a slice to change the original string.",
                "fix": "Slicing returns a new string. Assign it: word = word[:3].",
            },
            {
                "mistake": "Using a positive step with a start greater than the stop, such as word[5:2].",
                "fix": "The result is an empty string. Use a negative step to go backwards: word[5:2:-1].",
            },
        ],
        "exercise": "For text = \"AI Tora Platform\", print the word Tora using a slice, print the last 8 characters, and print the whole text reversed.",
        "solution": """text = "AI Tora Platform"

print(text[3:7])
print(text[-8:])
print(text[::-1])""",
        "exercise_explanation": """
In "AI Tora Platform" the letter T is at index 3, and the word has four
letters, so the slice is [3:7]. The word Platform has 8 letters, so
text[-8:] starts 8 from the end and runs to the end. The step -1 reverses
the entire string.
""",
        "practice_questions": [
            {"q": "What is \"Python\"[1:4]?",
             "a": "yth. It takes indexes 1, 2, and 3."},
            {"q": "What does text[:2] return?",
             "a": "The first two characters."},
            {"q": "How do you get the last 4 characters of a string?",
             "a": "text[-4:]"},
            {"q": "What does \"abc\"[::-1] return?",
             "a": "cba"},
            {"q": "Does slicing change the original string?",
             "a": "No. It returns a new string, and the original stays the same."},
        ],
        "takeaways": [
            "The slice form is text[start:stop:step].",
            "start is included and stop is excluded.",
            "Leaving out start or stop slices from the beginning or to the end.",
            "text[::-1] reverses a string.",
            "Slicing returns a new string and never changes the original.",
        ],
        "summary": "Slicing extracts part of a string with [start:stop:step], where stop is excluded. Omitted values mean the beginning or end, a negative step reverses direction, and the result is always a new string.",
    },

    "Common String Methods": {
        "objectives": [
            "Change case with upper(), lower(), and title().",
            "Clean text with strip() and replace().",
            "Split a string into a list and join a list into a string.",
            "Search with find(), startswith(), and count().",
        ],
        "prerequisites": [
            "Strings and String Indexing",
            "String Slicing",
        ],
        "explanation": """
A method is a function that belongs to a value, and is called with a dot:
text.upper(). Strings have many useful methods.

Case: upper() makes all letters capitals, lower() makes them small, and
title() capitalises each word.

Cleaning: strip() removes spaces (and new lines) from both ends.
replace(old, new) replaces every occurrence of old with new.

Splitting and joining: split() breaks a string into a list of words.
With no argument it splits on whitespace. split("@") splits on the given
text. "-".join(words) joins a list of strings, putting the text before
join between them.

Searching: find(text) returns the index of the first match, or -1 if
there is none. startswith() and endswith() return True or False.
count() returns how many times some text appears.

Strings are immutable, so none of these methods change the original.
Each one returns a new value, which you must store or print.
""",
        "terminology": {
            "method": "A function attached to a value, called with dot notation.",
            "whitespace": "Spaces, tabs, and new lines.",
            "substring": "A piece of text found inside a larger string.",
            "delimiter": "The character or text that marks where to split.",
            "return value": "The result a method gives back to the code that called it.",
        },
        "how_it_works": """
When Python runs clean.upper(), it looks at the string clean, creates a
new string with every letter converted, and returns it. The original
string is untouched. Methods can be chained, because each one returns a
string: text.strip().lower() first removes the spaces, then converts the
result to lowercase.
""",
        "steps": [
            "Set text = \"  Learn Python Today  \" and clean it with strip().",
            "Convert the cleaned text with upper() and lower().",
            "Replace Today with Daily using replace().",
            "Use split() to get the list [\"Learn\", \"Python\", \"Today\"].",
            "Join the list again with \"-\".join(words).",
            "Use find(\"Python\") to get index 6 and find(\"Java\") to get -1.",
            "Test startswith(\"Learn\") and count(\"n\") on the cleaned text.",
        ],
        "applications": [
            "Cleaning user input before comparing it.",
            "Making email addresses lowercase.",
            "Splitting a sentence into words to count them.",
            "Replacing placeholders in a template.",
        ],
        "example": """text = "  Learn Python Today  "

clean = text.strip()
print(clean)
print(clean.upper())
print(clean.lower())
print(clean.replace("Today", "Daily"))

words = clean.split()
print(words)
print("-".join(words))

print(clean.find("Python"))
print(clean.find("Java"))
print(clean.startswith("Learn"))
print(clean.count("n"))""",
        "code_explanation": [
            "text.strip(): removes the spaces at both ends and returns a new string.",
            "clean.upper() and clean.lower(): return capital and small letter versions.",
            "clean.replace(\"Today\", \"Daily\"): returns a copy with the word changed.",
            "clean.split(): splits on spaces into a list of three words.",
            "\"-\".join(words): joins the list, putting a hyphen between the words.",
            "clean.find(\"Python\"): the word starts at index 6, so 6 is returned.",
            "clean.find(\"Java\"): not found, so -1 is returned.",
            "clean.startswith(\"Learn\"): True, because the text begins with Learn.",
            "clean.count(\"n\"): counts the letter n, which appears twice (Learn and Python).",
        ],
        "output": """Learn Python Today
LEARN PYTHON TODAY
learn python today
Learn Python Daily
['Learn', 'Python', 'Today']
Learn-Python-Today
6
-1
True
2""",
        "common_mistakes": [
            {
                "mistake": "Calling text.upper() and expecting text itself to change.",
                "fix": "Strings are immutable. Store the result: text = text.upper().",
            },
            {
                "mistake": "Forgetting the brackets: text.upper",
                "fix": "Without brackets you get the method itself, not its result. Write text.upper().",
            },
            {
                "mistake": "Using find() in an if as if it returned True or False.",
                "fix": "find() returns an index, and 0 is a valid index. Use the in operator or compare with -1.",
            },
            {
                "mistake": "Writing words.join(\"-\") instead of \"-\".join(words).",
                "fix": "The separator comes before join, and the list goes inside the brackets.",
            },
        ],
        "exercise": "The text user_input = \"  ALICE@Example.COM  \" is an email typed by a user. Clean it by removing the spaces and converting it to lowercase, then print the whole email and the domain part (after the @).",
        "solution": """user_input = "  ALICE@Example.COM  "

email = user_input.strip().lower()
domain = email.split("@")[1]

print(email)
print(domain)""",
        "exercise_explanation": """
strip() removes the spaces and lower() converts the result, and the two
methods are chained. split(\"@\") returns the list [\"alice\", \"example.com\"],
and index 1 selects the second part, the domain.
""",
        "practice_questions": [
            {"q": "What does \"hello world\".title() return?",
             "a": "Hello World"},
            {"q": "What does \"a,b,c\".split(\",\") return?",
             "a": "['a', 'b', 'c']"},
            {"q": "What does \"banana\".count(\"a\") return?",
             "a": "3"},
            {"q": "Why does s.lower() on its own not change s?",
             "a": "Strings are immutable. The method returns a new string, which must be stored: s = s.lower()."},
            {"q": "What does \"python\".find(\"z\") return?",
             "a": "-1, because z is not found."},
        ],
        "takeaways": [
            "String methods return new strings; they never change the original.",
            "strip(), lower(), and replace() clean and normalise text.",
            "split() makes a list and join() builds a string from a list.",
            "find() returns an index or -1; startswith() and count() answer other questions.",
            "Methods can be chained: text.strip().lower().",
        ],
        "summary": "String methods change case, clean, split, join, and search text. Each returns a new value, so store the result. Chaining methods is a clean way to prepare user input.",
    },

    "String Formatting with f-Strings": {
        "objectives": [
            "Insert variables and expressions into a string with an f-string.",
            "Format numbers to a fixed number of decimal places.",
            "Add thousands separators and percentages.",
            "Align text and pad numbers with zeros.",
        ],
        "prerequisites": [
            "Printing and Formatting Output",
            "Strings and String Indexing",
            "Arithmetic Operators",
        ],
        "explanation": """
An f-string is a string that starts with the letter f before the opening
quote. Anything inside curly braces {} is evaluated and inserted into the
text.

f"Hello, {name}!" puts the value of name inside the sentence. You can
place a whole expression in the braces: f"{a + b}".

After the value you can add a colon and a format specification to
control how it looks:

{marks:.1f}    one decimal place (f means fixed-point)
{price:,.2f}   thousands separators and two decimals
{ratio:.1%}    shows 0.256 as 25.6%
{name:<8}      left-align in a width of 8
{name:>8}      right-align
{name:^8}      centre
{n:03d}        whole number padded with zeros to 3 digits

{name=} prints both the expression and its value, such as name='Asha'.
It is useful for quick debugging.

To print a real brace, double it: {{ and }}.

f-strings are shorter and clearer than joining strings with +, and they
convert numbers to text for you.
""",
        "terminology": {
            "f-string": "A string literal with an f prefix that evaluates expressions inside braces.",
            "placeholder": "A pair of braces {} where a value is inserted.",
            "format specification": "The part after the colon that controls how a value is displayed.",
            "precision": "The number of digits shown after the decimal point.",
            "alignment": "Whether text is placed to the left, right, or centre of a given width.",
            "width": "The minimum number of characters a value takes up.",
        },
        "how_it_works": """
When Python reaches an f-string it evaluates each expression inside the
braces, converts the result to text using the format specification (if
any), and builds the final string. Formatting only changes how the value
is displayed. It does not change the stored number: with marks = 87.456,
the f-string {marks:.1f} shows 87.5, but marks is still 87.456.
""",
        "steps": [
            "Set name = \"Asha\", marks = 87.456, and price = 1234567.891.",
            "Write f\"Hello, {name}!\" to insert the name.",
            "Write {marks:.1f} to show the mark rounded to one decimal place: 87.5.",
            "Put a calculation in the braces: {marks + 2.5:.2f} shows 89.96.",
            "Write {price:,.2f} to add commas and two decimals: 1,234,567.89.",
            "Write {0.256:.1%} to show a percentage: 25.6%.",
            "Use <, >, and ^ with a width of 8 to align the name inside bars.",
            "Use {7:03d} to pad a number with zeros: 007.",
            "Use {name=} to print the name together with its value.",
        ],
        "applications": [
            "Printing receipts and invoices with neat money values.",
            "Showing scores and percentages in a quiz result.",
            "Building messages that include a user's name.",
            "Making aligned tables in a terminal program.",
            "Debugging by printing a variable's name and value.",
        ],
        "example": """name = "Asha"
marks = 87.456
price = 1234567.891

print(f"Hello, {name}!")
print(f"Marks: {marks:.1f}")
print(f"Next mark: {marks + 2.5:.2f}")
print(f"Price: {price:,.2f}")
print(f"Ratio: {0.256:.1%}")
print(f"|{name:<8}|{name:>8}|{name:^8}|")
print(f"{7:03d}")
print(f"{name=}")""",
        "code_explanation": [
            "name, marks, price: three variables used in the placeholders.",
            "f\"Hello, {name}!\": inserts the value of name into the sentence.",
            "{marks:.1f}: .1f rounds to one decimal place, so 87.456 is shown as 87.5.",
            "{marks + 2.5:.2f}: the expression is calculated first (89.956), then shown with two decimals as 89.96.",
            "{price:,.2f}: the comma adds thousands separators and .2f shows two decimals.",
            "{0.256:.1%}: .1% multiplies by 100, shows one decimal, and adds a percent sign.",
            "{name:<8}, {name:>8}, {name:^8}: left, right, and centre alignment in a width of 8.",
            "{7:03d}: d means whole number, 3 is the width, and the 0 pads with zeros.",
            "{name=}: shows the expression and its value, name='Asha'.",
        ],
        "output": """Hello, Asha!
Marks: 87.5
Next mark: 89.96
Price: 1,234,567.89
Ratio: 25.6%
|Asha    |    Asha|  Asha  |
007
name='Asha'""",
        "common_mistakes": [
            {
                "mistake": "Forgetting the f before the quote: \"Hello, {name}\"",
                "fix": "Without the f the braces are printed as plain text. Write f\"Hello, {name}\".",
            },
            {
                "mistake": "Using a format code that does not match the type, such as {name:.2f} for text.",
                "fix": "f is for numbers. Use it with int or float values only.",
            },
            {
                "mistake": "Using the same quote inside the braces as the one around the f-string, in older Python.",
                "fix": "Use different quotes: f\"{student['name']}\". Python 3.12 and later allows the same quotes.",
            },
            {
                "mistake": "Expecting formatting to change the stored value.",
                "fix": "The f-string only changes how the value is displayed. Use round() if you need to change the number.",
            },
        ],
        "exercise": "For product = \"Notebook\", qty = 3, and unit_price = 45.5, print one line in the form: Notebook: 3 x 45.50 = 136.50, using an f-string with two decimals for the money values.",
        "solution": """product = "Notebook"
qty = 3
unit_price = 45.5

print(f"{product}: {qty} x {unit_price:.2f} = {qty * unit_price:.2f}")""",
        "exercise_explanation": """
The text parts stay as they are, and each placeholder inserts a value.
{unit_price:.2f} shows 45.5 with two decimals as 45.50. The total is
calculated inside the braces, qty * unit_price, which is 136.5, and
.2f shows it as 136.50. The quantity is a whole number, so it needs no
format code.
""",
        "practice_questions": [
            {"q": "What does f\"{3 + 4}\" produce?",
             "a": "7. The expression in the braces is evaluated."},
            {"q": "What does f\"{2.5:.2f}\" produce?",
             "a": "2.50"},
            {"q": "How do you show 1000000 as 1,000,000?",
             "a": "f\"{1000000:,}\""},
            {"q": "How do you print a literal curly brace in an f-string?",
             "a": "Double it: {{ prints { and }} prints }."},
            {"q": "What does f\"{5:03d}\" produce?",
             "a": "005"},
        ],
        "takeaways": [
            "An f-string starts with f and evaluates expressions inside {}.",
            "A colon adds a format specification: .2f, :, .1%, <, >, ^, and 03d.",
            "Formatting changes the display, not the stored value.",
            "{name=} is a handy debugging shortcut.",
            "Double the braces to print { or }.",
        ],
        "summary": "f-strings insert values and calculations into text, and format specifications control decimals, separators, percentages, alignment, and padding. They are clearer than joining strings, and only change how a value looks.",
    },
}


PYTHON_LESSONS_BATCH5 = {

    "Lists and List Operations": {
        "objectives": [
            "Create a list and read its items by index.",
            "Add items with append() and insert(), and remove them with remove() and pop().",
            "Change an item in place and explain why lists are mutable.",
            "Use len(), in, + and * with lists.",
        ],
        "prerequisites": [
            "Python Data Types",
            "Strings and String Indexing",
            "For Loops",
        ],
        "explanation": """
A list is an ordered collection of items written in square brackets,
separated by commas: ["red", "green", "blue"]. A list can hold any
kind of value, and it can mix types, such as [1, "two", 3.0].

Items are read by index, exactly like characters in a string: the first
is at 0 and the last is at -1.

Unlike strings, lists are mutable: you can change them after they are
created. Assigning to an index replaces that item. append(x) adds x to
the end, insert(i, x) adds x at position i, remove(x) deletes the first
item equal to x, and pop() removes and returns the last item (or the
item at a given index).

len(items) is the number of items, and x in items tests membership.
The + operator joins two lists into a new one, and * repeats a list.

Be careful with a copy: b = a does not copy a list. Both names point to
the same list, so a change through one name appears in the other.
""",
        "terminology": {
            "list": "An ordered, changeable collection of items.",
            "element": "One item inside a list.",
            "mutable": "Able to be changed after it is created.",
            "append": "Add an item to the end of a list.",
            "pop": "Remove an item and give it back as the result.",
            "alias": "A second name that refers to the same object.",
        },
        "how_it_works": """
Python stores a list as an ordered row of references to its items.
Indexing jumps straight to a position. append() adds to the end, which is
quick, while insert() near the start has to shift the other items along.
Methods such as append(), insert(), remove(), and pop() change the
existing list and return nothing useful (append() returns None), unlike
string methods, which return new strings.
""",
        "steps": [
            "Create colors = [\"red\", \"green\", \"blue\"] and print the list.",
            "Read the first and last items with colors[0] and colors[-1].",
            "Add \"yellow\" to the end with append() and \"orange\" at position 1 with insert().",
            "Remove \"green\" with remove(), and take the last item off with pop().",
            "Check len(colors) and test \"blue\" in colors.",
            "Replace the first item with colors[0] = \"pink\".",
            "Join lists with + and repeat a list with * to create new lists.",
        ],
        "applications": [
            "Shopping lists, to-do lists, and playlists.",
            "Storing a set of marks or scores.",
            "Holding the results of a calculation to use later.",
            "Keeping a history of user actions in a game.",
        ],
        "example": """colors = ["red", "green", "blue"]
print(colors)
print(colors[0], colors[-1])

colors.append("yellow")
colors.insert(1, "orange")
print(colors)

colors.remove("green")
last = colors.pop()
print(last)
print(colors)

print(len(colors))
print("blue" in colors)

colors[0] = "pink"
print(colors)

print(colors + ["black"])
print(colors * 2)""",
        "code_explanation": [
            "colors = [...]: a list of three strings. print(colors) shows it with brackets.",
            "colors[0], colors[-1]: the first and last items.",
            "append(\"yellow\"): adds to the end. insert(1, \"orange\"): adds at index 1 and moves the rest along.",
            "remove(\"green\"): deletes the first item equal to green.",
            "last = colors.pop(): removes the last item, yellow, and stores it in last.",
            "len(colors): the number of items now in the list, 3.",
            "\"blue\" in colors: True, because blue is still in the list.",
            "colors[0] = \"pink\": replaces the item at index 0, which is possible because lists are mutable.",
            "colors + [\"black\"]: creates a new, longer list and leaves colors unchanged.",
            "colors * 2: creates a new list with the items repeated twice.",
        ],
        "output": """['red', 'green', 'blue']
red blue
['red', 'orange', 'green', 'blue', 'yellow']
yellow
['red', 'orange', 'blue']
3
True
['pink', 'orange', 'blue']
['pink', 'orange', 'blue', 'black']
['pink', 'orange', 'blue', 'pink', 'orange', 'blue']""",
        "common_mistakes": [
            {
                "mistake": "Using an index that does not exist: colors[5] on a three-item list.",
                "fix": "This raises IndexError. Check len(colors) first, or use a valid index.",
            },
            {
                "mistake": "Copying a list with b = a and then changing b.",
                "fix": "Both names refer to one list. Make a real copy with b = a.copy() or b = a[:].",
            },
            {
                "mistake": "Writing items = items.append(5).",
                "fix": "append() changes the list and returns None, so items becomes None. Just write items.append(5).",
            },
            {
                "mistake": "Calling pop() on an empty list.",
                "fix": "This raises IndexError. Test if items: before popping.",
            },
        ],
        "exercise": "Start with shopping = [\"milk\", \"eggs\"]. Add \"bread\" to the end, insert \"butter\" at the start, remove \"eggs\", and print the list followed by its length.",
        "solution": """shopping = ["milk", "eggs"]

shopping.append("bread")
shopping.insert(0, "butter")
shopping.remove("eggs")

print(shopping)
print(len(shopping))""",
        "exercise_explanation": """
append() puts bread at the end, giving milk, eggs, bread. insert(0, ...)
puts butter in front of everything. remove(\"eggs\") deletes the egg item,
leaving butter, milk, bread. The list has 3 items, which len() reports.
""",
        "practice_questions": [
            {"q": "What is the index of the last item in a list of 6 items?",
             "a": "5, or -1 counting from the end."},
            {"q": "What is the difference between append() and insert()?",
             "a": "append(x) adds x at the end. insert(i, x) adds x at position i."},
            {"q": "What does [1, 2] + [3] give?",
             "a": "[1, 2, 3], a new list."},
            {"q": "Why can you write a[0] = 9 for a list but not for a string?",
             "a": "Lists are mutable and strings are immutable."},
            {"q": "After b = a, does changing b[0] change a?",
             "a": "Yes. b = a makes both names refer to the same list."},
        ],
        "takeaways": [
            "A list is an ordered, changeable collection in square brackets.",
            "append(), insert(), remove(), and pop() change the list itself.",
            "Index, len(), and in work as they do for strings.",
            "b = a does not copy a list. Use a.copy().",
            "list methods usually return None, so do not assign their result.",
        ],
        "summary": "A list holds ordered, changeable items. You add, remove, and replace items in place, test membership with in, and join or repeat lists with + and *. Remember that assigning one list to another name does not copy it.",
    },

    "List Slicing and Methods": {
        "objectives": [
            "Slice lists with [start:stop:step].",
            "Sort a list in place with sort() and get a new sorted list with sorted().",
            "Use reverse(), index(), count(), extend(), and copy().",
            "Explain why result = nums.sort() gives None.",
        ],
        "prerequisites": [
            "Lists and List Operations",
            "String Slicing",
        ],
        "explanation": """
Slicing a list works exactly like slicing a string, but it returns a
new list: nums[1:4] gives the items at positions 1, 2, and 3. Leaving out
start or stop means the beginning or the end, and nums[::-1] gives a
reversed copy.

Lists have several useful methods.

sort() puts the list in order, changing the list itself. sort(reverse=True)
sorts from largest to smallest. sorted(nums) returns a new sorted list
and leaves nums unchanged.
reverse() flips the list in place.
index(x) gives the position of the first x, and raises an error if x is
missing.
count(x) says how many times x appears.
extend(other) adds every item of another list to the end. This differs
from append(), which would add the other list as a single item.
copy() makes a separate copy of the list.

The difference between sort() and sorted() is important: sort() is a
method that changes the list and returns None, while sorted() is a
function that returns a new list.
""",
        "terminology": {
            "in place": "Changing the original object instead of creating a new one.",
            "sort": "Arrange items in order, smallest to largest by default.",
            "extend": "Add all items of another list to the end of a list.",
            "shallow copy": "A new list that holds the same item objects as the original.",
            "key": "Not used here. It is the optional rule for sorting, covered later.",
        },
        "how_it_works": """
A slice builds a new list from the chosen positions. sort() rearranges
the existing list. sorted() builds a new list, sorts it, and gives it
back, so the original stays as it was. extend() loops through the other
list and adds each item to the end, so extend([10, 20]) adds two items,
while append([10, 20]) would add one item that is itself a list.
""",
        "steps": [
            "Start with nums = [5, 2, 9, 1, 7].",
            "Take slices: nums[1:4], nums[:2], nums[-2:], and nums[::-1].",
            "Use sorted(nums) to get a new sorted list, then print nums to show it is unchanged.",
            "Use nums.sort(reverse=True) to sort the list itself from largest to smallest.",
            "Use nums.reverse() to flip it back to ascending order.",
            "Use index(5) and count(5) to search.",
            "Add [10, 20] with extend(), then make backup = nums.copy() and change only backup.",
        ],
        "applications": [
            "Finding the highest or lowest scores.",
            "Sorting names alphabetically.",
            "Taking the first 10 results of a search.",
            "Merging two lists of data.",
        ],
        "example": """nums = [5, 2, 9, 1, 7]

print(nums[1:4])
print(nums[:2])
print(nums[-2:])
print(nums[::-1])

sorted_nums = sorted(nums)
print(sorted_nums)
print(nums)

nums.sort(reverse=True)
print(nums)
nums.reverse()
print(nums)

print(nums.index(5))
nums.extend([10, 20])
print(nums)
print(nums.count(5))

backup = nums.copy()
backup.append(99)
print(len(nums), len(backup))""",
        "code_explanation": [
            "nums[1:4]: items at positions 1, 2, and 3.",
            "nums[:2] and nums[-2:]: the first two and the last two items.",
            "nums[::-1]: a reversed copy. nums itself is not changed.",
            "sorted(nums): a new sorted list. print(nums) afterwards shows the original order.",
            "nums.sort(reverse=True): sorts nums itself from largest to smallest.",
            "nums.reverse(): flips the list in place, giving ascending order again.",
            "nums.index(5): position of the first 5, which is 2.",
            "nums.extend([10, 20]): adds two items to the end of nums.",
            "nums.count(5): how many times 5 appears, 1.",
            "backup = nums.copy(): a separate list. Adding 99 to backup does not change nums.",
        ],
        "output": """[2, 9, 1]
[5, 2]
[1, 7]
[7, 1, 9, 2, 5]
[1, 2, 5, 7, 9]
[5, 2, 9, 1, 7]
[9, 7, 5, 2, 1]
[1, 2, 5, 7, 9]
2
[1, 2, 5, 7, 9, 10, 20]
1
7 8""",
        "common_mistakes": [
            {
                "mistake": "Writing result = nums.sort() and expecting a sorted list.",
                "fix": "sort() returns None. Use result = sorted(nums), or call nums.sort() on its own line.",
            },
            {
                "mistake": "Using append([10, 20]) to add two items.",
                "fix": "That adds one item that is a list. Use extend([10, 20]).",
            },
            {
                "mistake": "Calling nums.index(42) when 42 is not in the list.",
                "fix": "This raises ValueError. Check with 42 in nums first.",
            },
            {
                "mistake": "Sorting a list that mixes numbers and strings.",
                "fix": "Python cannot compare 3 and \"a\", so it raises TypeError. Keep the types the same.",
            },
        ],
        "exercise": "For scores = [70, 85, 60, 95, 80], print the three highest scores in descending order, and then print their sum.",
        "solution": """scores = [70, 85, 60, 95, 80]

top_three = sorted(scores, reverse=True)[:3]

print(top_three)
print(sum(top_three))""",
        "exercise_explanation": """
sorted(scores, reverse=True) returns a new list from largest to smallest:
[95, 85, 80, 70, 60]. Slicing with [:3] keeps the first three items. The
built-in sum() adds up the numbers in a list: 95 + 85 + 80 = 260. Using
sorted() leaves the original scores list untouched.
""",
        "practice_questions": [
            {"q": "What does [10, 20, 30, 40][1:3] return?",
             "a": "[20, 30]"},
            {"q": "What is the difference between sort() and sorted()?",
             "a": "sort() changes the list in place and returns None. sorted() returns a new sorted list."},
            {"q": "What does extend() do that append() does not?",
             "a": "extend() adds each item of another list. append() adds the whole object as one item."},
            {"q": "How do you count how many times 3 appears in a list called a?",
             "a": "a.count(3)"},
            {"q": "How do you make an independent copy of a list?",
             "a": "a.copy() or a[:]"},
        ],
        "takeaways": [
            "List slices return new lists.",
            "sort() changes the list; sorted() returns a new one.",
            "extend() adds many items; append() adds one.",
            "index() and count() search a list.",
            "Use copy() when you need a separate list.",
        ],
        "summary": "Slice a list to take part of it, sort it with sort() or sorted(), and use extend(), index(), count(), and copy() for common jobs. Remember that sort() returns None and that append() adds only one item.",
    },

    "Tuples and Tuple Operations": {
        "objectives": [
            "Create tuples and read their items by index.",
            "Explain how tuples differ from lists.",
            "Write a one-item tuple correctly.",
            "Unpack a tuple into several variables.",
        ],
        "prerequisites": [
            "Lists and List Operations",
            "Variables and Naming Rules",
        ],
        "explanation": """
A tuple is an ordered collection like a list, but it is immutable: once
created, its items cannot be changed, added, or removed. Tuples are
written with round brackets: (3, 4).

Because they are fixed, tuples are used for values that belong together
and should not change, such as a point (x, y), a date (2026, 10, 19), or
an RGB colour (255, 0, 0).

Indexing, slicing, len(), in, and + all work, as with lists. Only
two methods exist: count(x) and index(x). Trying to assign to an item,
as in point[0] = 9, raises TypeError.

A tuple with one item needs a trailing comma: (5,). Without the comma,
(5) is just the number 5 in brackets.

Unpacking assigns the items to separate variables in one line:
x, y = point. The number of variables must match the number of items.

Tuples are also what functions return when they send back several
values, and brackets are often optional: x, y = 3, 7 already uses tuples.
""",
        "terminology": {
            "tuple": "An ordered, unchangeable collection of items.",
            "immutable": "Cannot be changed after creation.",
            "unpacking": "Assigning the items of a tuple to separate variables.",
            "trailing comma": "The comma after the only item in a one-item tuple, as in (5,).",
            "record": "A group of related values stored together, such as a name and an age.",
        },
        "how_it_works": """
Python creates the tuple once and stores its items in order. Because the
tuple cannot change, Python can store it more compactly and treat it as
a safe, fixed value. To get a modified version you build a new tuple,
for example by joining two tuples with +, or by converting to a list
with list(), changing it, and converting back with tuple().
""",
        "steps": [
            "Create point = (3, 4) and read point[0] and len(point).",
            "Unpack it: x, y = point gives x = 3 and y = 4.",
            "Create single = (5,) and not_tuple = (5), and compare their types.",
            "Create days = (\"Mon\", \"Tue\", \"Mon\") and use count() and index().",
            "Join tuples with point + (5,) to make a new tuple (3, 4, 5).",
            "Convert to a list, change it, and convert back to get a changed tuple.",
        ],
        "applications": [
            "Coordinates and dimensions such as (width, height).",
            "Dates and times as fixed groups of numbers.",
            "Returning more than one value from a function.",
            "Dictionary keys that need more than one part.",
        ],
        "example": """point = (3, 4)
print(point[0])
print(len(point))

x, y = point
print(x, y)

single = (5,)
not_tuple = (5)
print(type(single))
print(type(not_tuple))

days = ("Mon", "Tue", "Mon")
print(days.count("Mon"))
print(days.index("Tue"))

print(point + (5,))

items = list(point)
items.append(5)
print(tuple(items))""",
        "code_explanation": [
            "point = (3, 4): a tuple of two numbers. point[0] is 3 and len(point) is 2.",
            "x, y = point: unpacks the two items into two variables.",
            "single = (5,): the comma makes it a tuple of one item.",
            "not_tuple = (5): without the comma, the brackets are just grouping, so it is an int.",
            "type(...): shows tuple for the first and int for the second.",
            "days.count(\"Mon\"): Mon appears twice. days.index(\"Tue\"): Tue is at position 1.",
            "point + (5,): creates a new tuple (3, 4, 5). The original is unchanged.",
            "list(point), append(5), tuple(items): the way to produce a changed tuple.",
        ],
        "output": """3
2
3 4
<class 'tuple'>
<class 'int'>
2
1
(3, 4, 5)
(3, 4, 5)""",
        "common_mistakes": [
            {
                "mistake": "Writing a one-item tuple as (5).",
                "fix": "That is just the number 5. Write (5,) with a trailing comma.",
            },
            {
                "mistake": "Trying to change an item: point[0] = 9.",
                "fix": "Tuples are immutable, so this raises TypeError. Build a new tuple instead.",
            },
            {
                "mistake": "Unpacking into the wrong number of variables: a, b = (1, 2, 3).",
                "fix": "This raises ValueError. Provide one variable for each item.",
            },
            {
                "mistake": "Using append() on a tuple.",
                "fix": "Tuples have no append(). Convert to a list, or join with +.",
            },
        ],
        "exercise": "Store a student as the tuple (\"Asha\", 19, \"CS\"). Unpack it into name, age, and course, and print: Asha is 19 years old and studies CS",
        "solution": """student = ("Asha", 19, "CS")

name, age, course = student

print(name, "is", age, "years old and studies", course)""",
        "exercise_explanation": """
The tuple has three items, so three variables are needed on the left.
Python assigns them in order: name gets Asha, age gets 19, and course
gets CS. print() then joins the pieces with spaces to make the sentence.
""",
        "practice_questions": [
            {"q": "How is a tuple different from a list?",
             "a": "A tuple is immutable. A list can be changed."},
            {"q": "What type is (7)? What type is (7,)?",
             "a": "(7) is an int. (7,) is a tuple."},
            {"q": "Which two methods does a tuple have?",
             "a": "count() and index()."},
            {"q": "After a, b = (10, 20), what is b?",
             "a": "20"},
            {"q": "How can you get a tuple like (1, 2) with an extra item 3?",
             "a": "Join it with another tuple: (1, 2) + (3,)."},
        ],
        "takeaways": [
            "Tuples are ordered and immutable.",
            "A one-item tuple needs a trailing comma.",
            "Unpacking assigns each item to its own variable.",
            "Tuples have only count() and index() as methods.",
            "Use tuples for fixed groups of related values.",
        ],
        "summary": "A tuple is a fixed, ordered group of values. Use it when the data should not change, remember the comma in a one-item tuple, and unpack tuples into separate variables for clear code.",
    },

    "Sets and Set Operations": {
        "objectives": [
            "Create a set and explain that it holds unique, unordered items.",
            "Remove duplicates from a list using a set.",
            "Add and remove items with add(), remove(), and discard().",
            "Use union, intersection, difference, and symmetric difference.",
        ],
        "prerequisites": [
            "Lists and List Operations",
            "Assignment and Membership Operators",
        ],
        "explanation": """
A set is an unordered collection of unique items, written in curly
braces: {1, 2, 3}. Duplicates are removed automatically, and there is no
index, because a set has no fixed order. The items must be immutable,
so numbers, strings, and tuples are allowed, but lists are not.

Sets are very good at two things: removing duplicates, set(items), and
testing membership, which is fast even for large sets.

You can change a set. add(x) adds an item, remove(x) deletes it and
raises an error if it is missing, and discard(x) deletes it quietly.

Sets support maths operations:
a | b    union: everything in a or b
a & b    intersection: items in both
a - b    difference: items in a but not in b
a ^ b    symmetric difference: items in exactly one of them

An empty set must be written set(), because {} makes an empty dictionary.

Because the order is not fixed, a printed set may appear in any order.
Use sorted(my_set) when you want a predictable order.
""",
        "terminology": {
            "set": "An unordered collection of unique items.",
            "union": "All items that are in either set.",
            "intersection": "Items that are in both sets.",
            "difference": "Items in the first set that are not in the second.",
            "hashable": "Able to be used in a set or as a dictionary key. Immutable types are hashable.",
            "duplicate": "A repeated copy of a value.",
        },
        "how_it_works": """
A set stores its items using a hash of each value, which lets Python
check whether an item is present almost instantly, without scanning the
whole collection. Adding an item that already exists changes nothing.
The set operators build new sets from the items of the two sets, so the
originals are not changed.
""",
        "steps": [
            "Turn [1, 2, 2, 3, 3, 3] into a set to remove the duplicates.",
            "Print sorted(unique) to get a predictable order: [1, 2, 3].",
            "Create a = {1, 2, 3, 4} and b = {3, 4, 5, 6}.",
            "Find the union a | b, the intersection a & b, the difference a - b, and a ^ b.",
            "Use add(10) and discard(1) to change a.",
            "Test 3 in a, and compare type({}) with type(set()).",
        ],
        "applications": [
            "Removing duplicate email addresses from a list.",
            "Finding students who attend both of two classes.",
            "Checking which tags two articles share.",
            "Fast checks for words in a large vocabulary.",
        ],
        "example": """nums = [1, 2, 2, 3, 3, 3]
unique = set(nums)
print(sorted(unique))
print(len(unique))

a = {1, 2, 3, 4}
b = {3, 4, 5, 6}
print(sorted(a | b))
print(sorted(a & b))
print(sorted(a - b))
print(sorted(a ^ b))

a.add(10)
a.discard(1)
print(sorted(a))
print(3 in a)

print(type({}))
print(type(set()))""",
        "code_explanation": [
            "set(nums): builds a set from the list and drops the repeats.",
            "sorted(unique): turns the set into a sorted list so the order is predictable.",
            "len(unique): only 3 distinct values remain.",
            "a | b: union, all numbers from 1 to 6.",
            "a & b: intersection, just 3 and 4.",
            "a - b: difference, items only in a: 1 and 2.",
            "a ^ b: symmetric difference, items in exactly one set: 1, 2, 5, and 6.",
            "a.add(10) and a.discard(1): change the set a in place.",
            "3 in a: a fast membership test, True.",
            "type({}) and type(set()): shows that empty braces make a dict, not a set.",
        ],
        "output": """[1, 2, 3]
3
[1, 2, 3, 4, 5, 6]
[3, 4]
[1, 2]
[1, 2, 5, 6]
[2, 3, 4, 10]
True
<class 'dict'>
<class 'set'>""",
        "common_mistakes": [
            {
                "mistake": "Creating an empty set with {}.",
                "fix": "That creates a dictionary. Use set().",
            },
            {
                "mistake": "Trying to read a set item by index: my_set[0].",
                "fix": "Sets are unordered and have no index. Loop over the set or convert it with list().",
            },
            {
                "mistake": "Putting a list inside a set: {[1, 2], 3}.",
                "fix": "Lists are mutable and cannot be set items. Use a tuple instead: {(1, 2), 3}.",
            },
            {
                "mistake": "Using remove() on an item that may not exist.",
                "fix": "remove() raises KeyError. Use discard() when the item might be missing.",
            },
        ],
        "exercise": "The lists python = [\"Asha\", \"Ravi\", \"Meena\"] and sql = [\"Ravi\", \"John\", \"Meena\"] hold the students of two classes. Print, in sorted order, the students who are in both classes and the students who are only in the Python class.",
        "solution": """python = ["Asha", "Ravi", "Meena"]
sql = ["Ravi", "John", "Meena"]

both = set(python) & set(sql)
only_python = set(python) - set(sql)

print(sorted(both))
print(sorted(only_python))""",
        "exercise_explanation": """
Converting each list to a set allows set operators. The intersection &
keeps names that are in both: Meena and Ravi. The difference - keeps names
in the Python set that are not in the SQL set: Asha. sorted() puts the
results in a fixed order, because sets themselves have none.
""",
        "practice_questions": [
            {"q": "What does set([5, 5, 6]) give?",
             "a": "{5, 6}. The duplicate is removed."},
            {"q": "How do you create an empty set?",
             "a": "set(). Empty braces {} make an empty dictionary."},
            {"q": "What is {1, 2, 3} & {2, 3, 4}?",
             "a": "{2, 3}, the items in both sets."},
            {"q": "What is the difference between remove() and discard()?",
             "a": "remove() raises KeyError for a missing item. discard() does nothing."},
            {"q": "Why can a set not contain a list?",
             "a": "A list is mutable and not hashable, so it cannot be a set item."},
        ],
        "takeaways": [
            "A set holds unique items and has no order or index.",
            "set(items) removes duplicates.",
            "| & - ^ give union, intersection, difference, and symmetric difference.",
            "An empty set is set(), not {}.",
            "Use sorted() when you need a predictable order.",
        ],
        "summary": "Sets store unique values and make membership tests and comparisons between groups easy. Use set() to remove duplicates, the operators | & - ^ to combine sets, and sorted() when you want to display them in order.",
    },

    "Dictionaries and Key-Value Pairs": {
        "objectives": [
            "Create a dictionary and read values by key.",
            "Use get() to read safely with a default.",
            "Add, change, and delete entries.",
            "Loop over keys, values, and items.",
        ],
        "prerequisites": [
            "Lists and List Operations",
            "Tuples and Tuple Operations",
            "For Loops",
        ],
        "explanation": """
A dictionary stores data as key-value pairs, written in curly braces:
{"name": "Asha", "age": 19}. You look up a value using its key, not a
position number, so student["name"] gives "Asha".

Keys must be unique and immutable, so strings, numbers, and tuples work.
Values can be anything, including lists and other dictionaries. Since
Python 3.7, a dictionary remembers the order in which items were added.

Reading a missing key with square brackets raises KeyError. The method
get(key) returns None instead, and get(key, default) returns your
default value.

Assigning to a key either updates it, if it exists, or adds it, if it
does not: student["age"] = 20. del student["course"] deletes an entry.

keys() gives the keys, values() the values, and items() the (key, value)
pairs, which is the usual way to loop: for key, value in student.items().
The in operator checks keys, and len() counts the pairs.
""",
        "terminology": {
            "dictionary": "A collection of key-value pairs.",
            "key": "The unique label used to find a value.",
            "value": "The data stored under a key.",
            "item": "One key-value pair.",
            "KeyError": "The error raised when a key is not found.",
            "default value": "The value returned by get() when the key is missing.",
        },
        "how_it_works": """
Python turns each key into a number using a hash, and uses that number
to find the matching value quickly, no matter how large the dictionary
is. This is why keys must be hashable. Looking up with square brackets
fails if the key is absent. get() performs the same lookup but returns
a fallback instead of failing.
""",
        "steps": [
            "Create student = {\"name\": \"Asha\", \"age\": 19, \"course\": \"CS\"} and read student[\"name\"].",
            "Compare student.get(\"email\") with student.get(\"email\", \"not given\").",
            "Change the age with student[\"age\"] = 20.",
            "Add a new entry with student[\"email\"] = \"asha@example.com\".",
            "Delete the course with del student[\"course\"] and print the dictionary.",
            "Print list(student.keys()) and list(student.values()).",
            "Loop with for key, value in student.items(), then test \"age\" in student and len(student).",
        ],
        "applications": [
            "Storing a user's profile.",
            "Counting how many times each word appears.",
            "Looking up a price by product name.",
            "Representing JSON data from web services.",
        ],
        "example": """student = {"name": "Asha", "age": 19, "course": "CS"}

print(student["name"])
print(student.get("email"))
print(student.get("email", "not given"))

student["age"] = 20
student["email"] = "asha@example.com"
del student["course"]
print(student)

print(list(student.keys()))
print(list(student.values()))

for key, value in student.items():
    print(key, "->", value)

print("age" in student)
print(len(student))""",
        "code_explanation": [
            "student = {...}: three key-value pairs.",
            "student[\"name\"]: looks up the value stored under name.",
            "student.get(\"email\"): no such key, so it returns None instead of raising an error.",
            "student.get(\"email\", \"not given\"): returns the default text for a missing key.",
            "student[\"age\"] = 20: updates an existing key.",
            "student[\"email\"] = ...: adds a new key and value.",
            "del student[\"course\"]: removes the course entry.",
            "keys() and values(): the keys and the values. list() makes them printable as lists.",
            "for key, value in student.items(): loops over each pair, unpacking it into two variables.",
            "\"age\" in student: checks the keys, so True. len(student): 3 pairs remain.",
        ],
        "output": """Asha
None
not given
{'name': 'Asha', 'age': 20, 'email': 'asha@example.com'}
['name', 'age', 'email']
['Asha', 20, 'asha@example.com']
name -> Asha
age -> 20
email -> asha@example.com
True
3""",
        "common_mistakes": [
            {
                "mistake": "Reading a key that is not there: student[\"phone\"].",
                "fix": "This raises KeyError. Use student.get(\"phone\") or check \"phone\" in student first.",
            },
            {
                "mistake": "Using a list as a key: {[1, 2]: \"x\"}.",
                "fix": "Keys must be immutable. Use a tuple: {(1, 2): \"x\"}.",
            },
            {
                "mistake": "Repeating a key in the same dictionary.",
                "fix": "Only the last value is kept. Keys must be unique.",
            },
            {
                "mistake": "Using in to search the values: \"Asha\" in student.",
                "fix": "in checks keys. Use \"Asha\" in student.values().",
            },
        ],
        "exercise": "Create prices = {\"apple\": 120, \"banana\": 50}. Add \"mango\" with price 200, change the banana price to 60, and print each item as name -> price, followed by the total of all prices.",
        "solution": """prices = {"apple": 120, "banana": 50}

prices["mango"] = 200
prices["banana"] = 60

for name, price in prices.items():
    print(name, "->", price)

print("Total:", sum(prices.values()))""",
        "exercise_explanation": """
Assigning to a new key (mango) adds it, and assigning to an existing key
(banana) replaces its value. items() gives each name and price for the
loop. prices.values() holds 120, 60, and 200, and the built-in sum() adds
them to 380.
""",
        "practice_questions": [
            {"q": "How do you read the value stored under the key \"age\" in a dictionary d?",
             "a": "d[\"age\"], or d.get(\"age\") to avoid an error if it is missing."},
            {"q": "What does d.get(\"x\", 0) return when x is not a key?",
             "a": "0, the default value."},
            {"q": "How do you add or change an entry?",
             "a": "Assign to the key: d[key] = value."},
            {"q": "What does for k, v in d.items() give you?",
             "a": "Each key in k and its value in v, one pair per pass."},
            {"q": "What does \"a\" in d test?",
             "a": "Whether a is one of the keys of d."},
        ],
        "takeaways": [
            "A dictionary maps unique keys to values.",
            "Use d[key] for required keys and d.get(key, default) for optional ones.",
            "Assigning to a key adds or updates an entry.",
            "items() is the standard way to loop over a dictionary.",
            "in checks keys, not values.",
        ],
        "summary": "Dictionaries store values under unique keys and find them quickly. You read, add, update, and delete entries by key, use get() to avoid errors, and loop with items(). Remember that in tests keys only.",
    },
}


# Merge all detailed lesson batches before applying lesson content.
PYTHON_DETAILED_LESSONS.update(PYTHON_LESSONS_BATCH2)
PYTHON_DETAILED_LESSONS.update(PYTHON_LESSONS_BATCH3)
PYTHON_DETAILED_LESSONS.update(PYTHON_LESSONS_BATCH4)
PYTHON_DETAILED_LESSONS.update(PYTHON_LESSONS_BATCH5)

def apply_python_detailed_lessons():
    """Replace generic content with detailed Python lesson content."""
    python_course = LEARNING_CONTENT.get("Python Programming")

    if not python_course:
        return

    for lesson in python_course.get("sections", []):
        details = PYTHON_DETAILED_LESSONS.get(lesson["title"])

        if details is None:
            continue

        lesson["content"] = (
            f"📖 LESSON EXPLANATION\n\n"
            f"{details['explanation'].strip()}\n\n"
            f"💻 PRACTICAL EXAMPLE\n\n"
            f"{details['example']}\n\n"
            f"🔍 EXPECTED OUTPUT\n\n"
            f"{details['output']}\n\n"
            f"🧪 YOUR TURN TO PRACTISE\n\n"
            f"{details['exercise']}\n\n"
            f"✅ SUGGESTED SOLUTION\n\n"
            f"{details['solution']}\n\n"
            f"🎯 KEY TAKEAWAYS\n\n"
            + "\n".join(f"• {item}" for item in details["takeaways"])
        )

        # Preserve structured fields for future template improvements.
        lesson["explanation"] = details["explanation"].strip()
        lesson["example"] = details["example"]
        lesson["output"] = details["output"]
        lesson["exercise"] = details["exercise"]
        lesson["solution"] = details["solution"]
        lesson["takeaways"] = details["takeaways"]


apply_python_detailed_lessons()



if __name__ == "__main__":
    for category, data in LEARNING_CONTENT.items():
        print(f"{category}: {len(data['sections'])} lessons")



