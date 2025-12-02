CREATE DATABASE IF NOT EXISTS PUNE_BANK;
USE PUNE_BANK;

CREATE TABLE Customers(
    customer_id INT AUTO_INCREMENT PRIMARY KEY,
    first_name VARCHAR(50) NOT NULL,
    last_name VARCHAR(50) NOT NULL,
    email VARCHAR(50) UNIQUE NOT NULL,
    phone VARCHAR(15) NOT NULL,
    address TEXT,
    dob DATE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE accounts(
    account_id INT AUTO_INCREMENT PRIMARY KEY,
    customer_id INT NOT NULL,
    account_number VARCHAR(20) UNIQUE NOT NULL,
    account_type ENUM('Savings','Current','Fixed Deposit') NOT NULL,
    balance DECIMAL(15,2) DEFAULT 0.00,
    status ENUM('Active','Inactive','Closed') DEFAULT 'Active',
    create_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (customer_id) REFERENCES Customers(customer_id) ON DELETE CASCADE --If a record in the "parent" table (the table containing the primary key referenced by the foreign key) is deleted, all corresponding records in the "child" table (the table containing the foreign key) that reference the deleted parent record will also be automatically deleted.
);

CREATE TABLE transactions(
    transaction_id INT AUTO_INCREMENT PRIMARY KEY,
    account_id INT NOT NULL,
    transaction_type ENUM('Deposit','Withdrawl','Transfer') NOT NULL,
    amount DECIMAL(15,2) NOT NULL --TOTAL DIGIT 15 AND 2 DIGIT AFTER DECIMAL
    balance_after DECIMAL(15,2) NOT NULL,
    description TEXT,
    transaction_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (account_id) REFERENCES accounts(account_id) ON DELETE CASCADE 
);

CREATE TABLE Loan_Details(
    loan_id INT PRIMARY KEY AUTO_INCREMENT,
    customer_id INT NOT NULL,
    loan_account_number VARCHAR(50) NOT NULL,
    loan_type ENUM('Personal','Mortgage','Car','Business','Student') NOT NULL,
    loan_purpose TEXT,
    approval_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    Disbursement_date TIMESTAMP,
    principal_amount DECIMAL(15,2) DEFAULT 0.00,
    current_amount DECIMAL(15,2) DEFAULT principal_amount,
    loan_duration INT NOT NULL,
    maturity_date TIMESTAMP,
    interest_rate DECIMAL(5,4) NOT NULL,
    payment_frequency ENUM('Monthly','Quarterly') NOT NULL,
    collateral_type ENUM('Property','Vehicle','N/A'),
    status ENUM('Active','Closed'),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY(customer_id) REFERENCES Customers(cutomer_id) ON DELETE CASCADE
);

CREATE TABLE Loan_transactions(
    transaction_id INT AUTO_INCREMENT PRIMARY KEY,
    loan_id INT NOT NULL,
    transaction_type ENUM('Repayment','Disbursement') NOT NULL,
    amount DECIMAL(15,2) NOT NULL --TOTAL DIGIT 15 AND 2 DIGIT AFTER DECIMAL
    balance_after DECIMAL(15,2) NOT NULL,
    description TEXT,
    transaction_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (loan_id) REFERENCES Loan_Details(loan_id) ON DELETE CASCADE 
);



