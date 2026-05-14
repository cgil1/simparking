'''
@ IOC - Joan Quintana - 2024 - CE IABD
'''
import unittest
import os
import sys
from datetime import datetime
import HtmlTestRunner

sys.path.append("..")
from simulaciodades.simulaciodadestest import generar_diumenges, generar_dies_tots, generar_caps_de_setmana, generar_feiners, generar_matricules, generar_matricules_png

class TestNombreMatricules(unittest.TestCase):

	def test_nombre_frontals(self):
		carpeta = "../simulaciodades/matricules/frontal/"
		fitxers = os.listdir(carpeta)
		pngs = [f for f in fitxers if f.endswith(".png")]

		self.assertEqual(len(pngs), 6)

	def test_numero_matricules_generades(self):
		with open("../simulaciodades/data/matricules.txt", "r") as f:
			matricules = f.readlines()

		num_matricules = len(matricules)

		carpeta = "../simulaciodades/matricules/"
		fitxers = os.listdir(carpeta)
		pngs = [f for f in fitxers if f.endswith(".png")]

		self.assertEqual(len(pngs), num_matricules)

class TestGenerarDies(unittest.TestCase):
	"""
	Classe TestGenerarDies
	"""
	def test_generar_caps_de_setmana(self):
		"""
		Test la longitud de l'array de dies dissabte/diumenge entre 15/01/2024 i 31/12/2024
		"""
		dia_inici = datetime(2024, 1, 15, 0, 0, 0)
		dia_fi = datetime(2024, 12, 31, 23, 59, 59)
		arr = generar_caps_de_setmana(dia_inici, dia_fi)
		self.assertEqual(len(arr), 100)

	def test_generar_feiners(self):
		"""
		Test la longitud de l'array de dies dissabte/diumenge entre 15/01/2024 i 31/12/2024
		"""
		dia_inici = datetime(2024, 1, 22, 0, 0, 0)
		dia_fi = datetime(2024, 1, 26, 22, 0, 0)
		arr = generar_feiners(dia_inici, dia_fi)
		self.assertEqual(len(arr), 5)

	def test_generar_diumenges(self):
		dia_inici = datetime(2024, 1, 1)
		dia_fi = datetime(2024, 2, 1)
		arr = generar_diumenges(dia_inici, dia_fi)
		self.assertEqual(len(arr), 4)

	def test_generar_dies_tots(self):
		dia_inici = datetime(2024, 1, 22, 0, 0, 0)
		dia_fi = datetime(2024, 1, 26, 22, 0, 0)
		arr = generar_dies_tots(dia_inici, dia_fi)
		self.assertEqual(len(arr), 5)

class TestGenerarMatricules(unittest.TestCase):
	"""
	Classe TestGenerarMatricules
	"""
	def test_generar_fitxer_matricules(self):
		"""
		Test generar fitxer de matrícules amb 10 línies
		"""
		fitxer = '../data/matricules.txt'
		generar_matricules(10, fitxer)
		f = open(fitxer, 'r')
		arr_linies = f.readlines()
		self.assertEqual(len(arr_linies), 10)
		f.close()

if __name__ == '__main__':
	unittest.main()

