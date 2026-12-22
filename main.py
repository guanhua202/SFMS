# --------------🗂 Швейцарская система управления файлами

import zipfile
import json
import pickle
import csv
import os
import subprocess

subprocess.run('clear')
print('-------------- 🗂 Швейцарский нож ')
print('1. Работа с JSON файлом')
print('2. Работа с CSV файлом')
print('3. Работа с ZIP-файлом')
print('4. Работа с Pickle файлом/текстом')
print('---------------------------------------')

mode = int(input("Выберите расширение файла для работы: "))

def json_file(filename):
	print('-----------Работа с JSON------------------')
	print('1. Прочитать содержимое (десериализация)')
	print('2. Добавить объект (сериализация)')
	print('3. Создать новый объект (перезапись)')
	print('------------------------------------------')

	json_mode = int(input('Выберите режим работы: '))

	if json_mode == 1:
		with open(filename) as json_f:
			py_object = json.load(json_f)
			print(f'-----------Output {filename}')
			print(json.dumps(py_object, indent=2))
			print('------------------------------------')
	elif json_mode == 2:
		with open(filename) as json_f:
			py_object = (json.load(json_f), json.loads(input("Введите строку в формате json: ")))

		with open(filename, 'w') as json_f:
			json.dump(py_object, json_f, indent=3)
	elif json_mode == 3:
		try:
			json_text = input("Введите строку в формате json: ")
			py_object = json.loads(json_text)
		except json.decoder.JSONDecodeError:
			print(f'Ошибка! В json-объекте ключ всегда равен строке, нет кортежей, и всё исключительно в двойных кавычках')
		else:
			with open(filename, 'w') as json_f:
				json.dump(py_object, json_f, indent=3)

def csv_file(filename):
	delimiter = input('Укажите разделитель: ')

	with open(filename) as csv_f:
		rows = [*csv.reader(csv_f, delimiter=delimiter)]

	print('-----------Работа с CSV------------------')
	print('1. Прочитать содержимое')
	print('2. Добавить столбец')
	print('3. Добавить строку')
	print('4. Создать новую таблицу (перезапись)')
	print('------------------------------------------')

	csv_mode = int(input("Выберите тип работы: "))

	if csv_mode == 1:
		print(*rows, sep='\n')
	elif csv_mode == 2:
		header = rows[0]
		new_col = input('Название нового столбца: ')

		if new_col not in header:
			header.append(new_col)

		rows[0] = header

		with open(filename, 'w') as csv_f:
			writer = csv.writer(csv_f)
			writer.writerows(rows)

	elif csv_mode == 3:
		with open(filename, 'w') as csv_f:
			rows.append(input("Введите новую строку (с учётом разделителя): ").split(delimiter))
			writer = csv.writer(csv_f)
			writer.writerows(rows)
	elif csv_mode == 4:
		total_col = int(input('Кол-во столбцов: '))
		headers = [input(f"Название столбца №{i+1}: ") for i in range(0, total_col)]
		rows = [{header:input(f'Значение столбца {header}: ') for header in headers} for _ in range(0, int(input("Сколько строк добавить?: ")))]

		with open(filename, 'w') as csv_f:
			writer = csv.DictWriter(csv_f, fieldnames=headers, delimiter=delimiter)

			writer.writeheader()
			writer.writerows(rows)

def zip_file(filename):
	print('--------------------Работа с ZIP-----------------------')
	print('1. Вывести содержимое zip-файла')
	print('2. Разархивация (распаковка)')
	print('3. Архивация (упаковка)')
	print('-------------------------------------------------------')

	zip_mode = int(input('Выберите тип работы: '))

	with zipfile.ZipFile(filename) as zip_f:
		zip_objects = [zip_obj for zip_obj in zip_f.infolist()]

	if zip_mode == 1:
		print('----------------------------')
		print('1. Весь zip-файл (структуру)')
		print('2. Повверхностное чтение')
		print('3. Подробный вывод (с датой изменения, и размером)')
		print('----------------------------')

		zip_mode = int(input('Выберите доп.тип работы: '))

		if zip_mode == 1:
			for zip_obj in zip_objects:
				path = zip_obj.filename.rstrip('/').split('/')

				print((len(path) - 1) * '  ' + path[-1])

		elif zip_mode == 2:
			print('----------------------------')
			for zip_obj in zip_objects:
				if len(zip_obj.filename.replace('/', ' ').split()) <= 1:
					print(zip_obj.filename)
			print('----------------------------')

		elif zip_mode == 3:
			for zip_obj in zip_objects:
				path = zip_obj.filename.rstrip('/').split('/')
				print((len(path) - 1) * '  ' + path[-1])

	elif zip_mode == 2:

		print('----------------------------')
		print('1. Извлечь файл')
		print('2. Извлечь все файлы')
		print('----------------------------')

		zip_mode = int(input('Выберите доп.тип работы: '))

		if zip_mode == 1:
			for zip_obj in zip_objects:
				print(zip_obj.filename)

				select = int(input('Введите 1, чтобы выбрать последний файл (или 2, чтобы продолжить): '))

				if select == 1:

					with zipfile.ZipFile(filename) as zip_f:
						if zip_obj.is_dir():
							for zip_obj2 in zip_objects:
								if zip_obj.filename in zip_obj2.filename:
									zip_f.extract(zip_obj2.filename)
						else:
							zip_f.extract(zip_obj.filename)

				break

		elif zip_mode == 2:
			newdir = input('Название новой папки с архивом: ')
			with zipfile.ZipFile(filename) as zip_f:
				os.mkdir(newdir)
				zip_f.extractall(newdir)

	elif zip_mode == 3:
		newarchive = input('Название нового zip-архива: ')
		with zipfile.ZipFile(newarchive, 'a') as zip_f:

			for file in os.listdir():
				print(file)
				select = int(input('Введите 1, чтобы выбрать файл выше для архивации (или 2, чтобы продолжить): '))

				if select == 1:
					zip_f.write(file)

					break

def pickle_file(filename):
	print('-----------Работа с Pickle--------------')
	print('1. Прочитать содержимое (десериализация)')
	print('2. Записать объект (сериализация)')
	print('----------------------------------------')

	pickle_mode = int(input('Выберите режим работы: '))

	if pickle_mode == 1:
		with open(filename, 'rb') as pickle_f:
			while True:
				try:
					data = pickle.load(pickle_f)
					print(data)
				except EOFError:
					break
				
	elif pickle_mode == 2:	
		try:
			json_text = input("Введите json-объект: ")
			py_object = json.loads(json_text)
		except json.decoder.JSONDecodeError:
			print(f'Ошибка! В json-объекте ключ всегда равен строке, нет кортежей, и всё исключительно в двойных кавычках')
		else:
			with open(input('Название нового pickle-файла (с расширением): '), 'ab') as pickle_f:
				pickle.dump(py_object, pickle_f)

modes = {
			1: json_file,
			2: csv_file,
			3: zip_file,
			4: pickle_file,
		}

filename = input("Название файла: ")

if filename in os.listdir():
	modes[mode](filename)
else:
	print('Нет такого файла!')