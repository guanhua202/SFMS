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

def json_file(filename):
	print('-----------Работа с JSON------------------')
	print('1. Прочитать содержимое (десериализация)')
	print('2. Добавить объект (сериализация)')
	print('3. Создать новый объект (перезапись)')
	print('------------------------------------------')

	try:
		json_mode = int(input('Выберите режим работы: '))
	except ValueError:
		print('Для выбора используйте только цифры.')
	else:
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
				print('Новый объект записан.')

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
	
	try:
		csv_mode = int(input("Выберите тип работы: "))
	except ValueError:
		print('Для выбора используйте только цифры.')
	else:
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

	try:
		zip_mode = int(input('Выберите тип работы: '))
	except ValueError:
		print('Для выбора используйте только цифры.')
	else:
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
	
			try:		
				zip_mode = int(input('Выберите доп.тип работы: '))
			except ValueError:
				print('Для выбора используйте только цифры.')
			else:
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
				try:
					new_dir = input('Название новой папки с архивом: ')
					with open(new_dir, 'x') as f:
						pass
				except FileExistsError:
					print('Каталог уже существует.')
				else:
					with zipfile.ZipFile(filename) as zip_f:
						os.mkdir(new_dir)
						zip_f.extractall(new_dir)
	
		elif zip_mode == 3:
			try:
				new_zip = input('Название нового zip-архива: ')
				with open(new_zip, 'x'):
					pass
			except FileExistsError:
				print('Файл уже существует.')
			else:
				with zipfile.ZipFile(new_zip, 'w') as zip_f:
		
					for file in os.listdir():
						print(file)
	
						try:					
							select = int(input('Введите 1, чтобы выбрать файл выше для архивации (или 2, чтобы продолжить): '))
						except ValueError:
							print('Следуйте инструкции.')
						else:
							if select == 1:
								zip_f.write(file)
		
						break

def pickle_file(filename):
	print('-----------Работа с Pickle--------------')
	print('1. Прочитать содержимое (десериализация)')
	print('2. Создать новый pickle файл и записать объект (сериализация)')
	print('----------------------------------------')

	try:
		pickle_mode = int(input('Выберите режим работы: '))
	except ValueError:
		print('Для выбора используйте только цифры.')
	else:
		if pickle_mode == 1:
			with open(filename, 'rb') as pickle_f:
				while True:
					try:
						data = pickle.load(pickle_f)
					except EOFError:
						break
					else:
						print(data)
					
		elif pickle_mode == 2:
			json_text = input("Введите json-объект: ")
			
			try:
				py_object = json.loads(json_text)
			except json.decoder.JSONDecodeError:
				print(f'Ошибка! В json-объекте ключ всегда равен строке, нет кортежей, и всё исключительно в двойных кавычках')
			else:
				new_pkl = input('Название нового pickle-файла (с расширением): ')
				
				try:
					with open(new_pkl, 'x'):
						pass
				except FileExistsError:
					print('Файл уже существует.')
				else:	
					with open(new_pkl, 'wb') as pickle_f:
						pickle.dump(py_object, pickle_f)
					print('Объект создан и записан.')

try:
	mode = int(input("Выберите расширение файла для работы: "))
except ValueError:
	print('Для выбора используйте только цифры.')
else:
	modes = {
				1: json_file,
				2: csv_file,
				3: zip_file,
				4: pickle_file,
			}
	
	filename = input("Название файла: ")
	
	try:
		with open(filename):
			pass
	except FileNotFoundError:
		print('Файл не найден.')
	else:
		modes[mode](filename)
