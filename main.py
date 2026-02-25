# Here is a file attached. You have to perform the following operations of File Handling using Python.
f=open("codingal.txt","r")
print(f.read())
f.close()

f1=open("codingal1.txt","w")
f1.write("HII, my name is harshini and im shocked to see how easy file handling is!!!")
f1.close()

f2=open("codingal1.txt","a")
f2.write("\n hi, this content for appending.")
f2.close()
