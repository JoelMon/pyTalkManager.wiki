class Cooridnator (Brother) :
	'''These are the brothers that are cooridnators.'''
	def __init__(self) :
		pass
class Assignment :
	def __init__(self) :
		self.Spaker = None # string
		self.Talk = None # string
		self.Congregation = None # string
		self.Chairman = None # string
		self.Hospitality = None # string
		self.Date = None # string
		pass
class DB :
	'''The interface to the SQLite database.'''
	def __init__(self) :
		self.Path = None # string
		pass
	def Search (self) :
		# returns 
		pass
	def Write (self) :
		# returns 
		pass
class Brother :
	'''Class responsiable to interact with the Brother objects.'''
	def __init__(self) :
		self.First_Name = None # string
		self.Middle_Name = None # string
		self.Last_Name = None # string
		self.Email = None # string
		self.Phone = None # string
		self.Congregation = None # string
		self.Responsibility = None # string
		self.Capacity = None # list
		self.note = None # string
		pass
class Congregation :
	'''Class responsiable to interact with the Congregation objects.'''
	def __init__(self) :
		self.Name = None # string
		self.Address = None # string
		self.Phone = None # string
		pass
class Speaker (Brother) :
	'''These are the brothers that can give talks.'''
	def __init__(self) :
		pass
class Chairman (Brother) :
	'''These are the brothers that can be chairmans.'''
	def __init__(self) :
		pass
