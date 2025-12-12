drop table sucursal;
drop table prestamo;

create table sucursal
   (idsucursal		varchar(5),
    nombresucursal	varchar(15),
    ciudadsucursal     varchar(15),
    activos 		number,
    region varchar(2),
    primary key(idsucursal));


create table prestamo
   (noprestamo 	varchar(15),
    idsucursal	varchar(5),
    cantidad 	number,
    primary key(noprestamo));


insert into sucursal	values ('S0005', 'Round Hill',	'Horseneck',	8000000, 'B');
insert into sucursal	values ('S0006', 'Pownal',		'Bennington',	 400000, 'B');
insert into sucursal	values ('S0007', 'North Town',	'Rye',		3700000, 'B');
insert into sucursal	values ('S0008', 'Brighton',		'Brooklyn',		7000000, 'B');
insert into sucursal	values ('S0009', 'Central',		'Rye',		 400280, 'B');


insert into prestamo	values ('L-11',		'S0005',	900);
insert into prestamo	values ('L-20',		'S0007',	7500);
insert into prestamo	values ('L-21',		'S0009',	570);

