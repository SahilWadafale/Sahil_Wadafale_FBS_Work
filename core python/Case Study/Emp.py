class Employee:
    def _init_(self,eid, name, basic_sal):
        self.eid = eid
        self.name = name
        self.basic_sal = basic_sal

    def getEid(self):
        return self.eid

    def setEid(self, eid):
        self.eid = eid

    def getName(self):
        return self.name

    def setName(self, name):
        self.name = name
        

    def get_basic_sal(self):
        return self._basic_sal

    def set_basic_sal(self,sal):
        if sal > 0:
            self._basic_sal = sal
        else:
            print("Invalid sal amount!")

    def cal_sal(self):
        return self._basic_sal

    def __str__(self):
        return f"ID: {self.eid} | Name : {self.name} | Basic sal = {self._basic_sal}"