create database btth_ss18;
use btth_ss18;

create table departments(
	id INT primary key auto_increment,
    name VARCHAR(100) not null unique
);
INSERT INTO departments (id, name) VALUES
(1, 'Công nghệ thông tin'),
(2, 'Kinh tế');
create table students(
	id INT primary key auto_increment,
    full_name VARCHAR(100) not null,
    status enum('ACTIVE' , 'INACTIVE') not null default 'ACTIVE',
    departments_id INT,
    foreign key (departments_id) references departments(id)
);
INSERT INTO students (id, full_name, status, departments_id) VALUES
(1, 'Nguyễn Văn An', 'ACTIVE', 1),
(2, 'Trần Thị Bình', 'INACTIVE', 2);
create table courses(
	id INT primary key auto_increment,
    name VARCHAR(100) not null,
    status enum('OPEN' , 'CLOSED') not null
);
INSERT INTO courses (id, name, status) VALUES
(1, 'Lập trình Python', 'OPEN'),
(2, 'Cơ sở dữ liệu', 'OPEN'),
(3, 'Lập trình Java', 'CLOSED');
create table enrollments(
	id INT primary key auto_increment,
    student_id INT,
    foreign key (student_id) references students(id),
    course_id INT,
    foreign key (course_id) references courses(id)
);
INSERT INTO enrollments (id, student_id, course_id) VALUES
(1, 1, 1);