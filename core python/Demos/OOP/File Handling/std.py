import pickle
class student:
    def __init__(self,sname,sroll):
        self.sname=sname
        self.sroll=sroll
    def setSname(self,sname):
        self.sname=sname
    def getSname(self):
        return self.sname
    def setSroll(self,sroll):
        self.sroll=sroll
    def getSroll(self):
        return self.sroll

    def display(self):
        print("Name: ",self.sname)
        print("Roll: ",self.sroll)

    def __str__(self):
        return self.sname + " " + self.sroll

s1=student("SAhil","101")
s2=student("sai","102")
s3=student("vishvajit","103")

# list1=[str(s1),str(s2),str(s3)]
# print(list1)

# with open("student.txt",'w+') as f:
    # f.write(s1.getSname()+ s1.getSroll() + "\n")
    # f.write(s2.getSname()+ s2.getSroll() + "\n")
    # f.write(s3.getSname()+ s3.getSroll() + "\n")

    # f.writelines([str(s1) + "\n", str(s2) + "\n", str(s3) + "\n"])
    # f.seek(0)
    # print(f.read())



# what is pickling?
# - Pickling is the process of converting a Python object into a byte stream....
# which can then be saved to a file or transmitted over a network. This allows for the serialization of complex data structures, such as lists, dictionaries, and custom objects, so that they can be easily stored and later reconstructed (unpickled) back into their original form. The `pickle` module in Python provides functions for both pickling and unpickling objects.

# what is unpickling?
# - Unpickling is the process of converting a byte stream (created by pickling) back into a Python object...
# This allows you to retrieve the original data structure or object that was previously serialized and saved. The `pickle` module provides functions to unpickle objects, enabling you to restore them to their original state for further use in your program.

# we perform piclking and unpickling by using pickle module in which 
# -pickle.dump() is used to write the object and pickle.load() is used to read the object from the file.
# -pickle.dump(obj=, file_object) 
# -pickle.load(file_object)

f = open("student.txt",'wb+')
# pickle.dump(s1,f)
# d=pickle.load(f)
# print(str(d))

# how multiple objects can be pickled in a single file?
list1=[s1,s2,s3]
# d=[]
pickle.dump(list1,f)
f.seek(0)
d=pickle.load(f)
# print(str(d[0]))

for i in d:
    i.display()

f.close()