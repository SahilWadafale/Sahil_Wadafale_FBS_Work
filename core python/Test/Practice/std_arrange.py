import pickle
class student:
    def __init__(self,sname,sroll,smark):
        self.sname=sname
        self.sroll=sroll
        self.smark=smark
    def setSname(self,sname):
        self.sname=sname
    def getSname(self):
        return self.sname
    def setSroll(self,sroll):
        self.sroll=sroll
    def getSroll(self):
        return self.sroll
    def setMarks(self,smark):
        self.smark=smark
    def getMarks(self):
        return self.smark

    def display(self):
        print("Name: ",self.sname)
        print("Roll: ",self.sroll)
        print("Mark: ",self.smark)

    def __str__(self):
        return self.sname + " " + self.sroll + " " + self.smark

s1=student("SAhil","101","99")
s2=student("sai","102","93")
s3=student("vishvajit","103","97")

li = [s1,s2,s3]
print("Before Sorting")
li[0].display()
li[1].display()
li[2].display()

def sort(li):
    end = len(li)
    for i in range(1,end):
        for j in range(0,end-i):
            if li[j].getMarks() > li[j+1].getMarks():
                li[j] , li[j+1] = li[j+1], li[j]


print("After Sorting")
sort(li)

# with open("student.txt",'wb+') as f:
#     for i in li:
#         pickle.dump(i,f)
#     f.seek(0)
#     for i in range(len(li)):
#         d=pickle.load(f)
#         print(str(d))

with open("studen.txt",'w') as f:
    for i in li:
        f.write(str(i)+"\n")
    # f.seek(0)
    # for i in range(len(li)):
    #     d=f.readline()
    #     print(d)