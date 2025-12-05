
import tkinter as tk
from tkinter import messagebox
import csv, os

FILE_NAME = "students.csv"

class StudentManagementApp:
    def __init__(self, root):
        root.title("Student Management System")
        root.geometry("750x450")
        root.config(bg="#1e1e1e")

        tk.Label(root,text="Student Management System",font=("Arial",18,"bold"),
                 bg="#1e1e1e",fg="white").pack(pady=10)

        form=tk.Frame(root,bg="#1e1e1e"); form.pack(side=tk.LEFT,padx=20,pady=10)

        labels=["Roll No:","Name:","Class:","Email:"]
        self.entries=[]
        for i,lbl in enumerate(labels):
            tk.Label(form,text=lbl,bg="#1e1e1e",fg="white").grid(row=i,column=0,sticky="w")
            e=tk.Entry(form,width=25); e.grid(row=i,column=1,pady=5); self.entries.append(e)

        btn_frame=tk.Frame(form,bg="#1e1e1e"); btn_frame.grid(row=4,column=0,columnspan=2,pady=10)
        tk.Button(btn_frame,text="Add",width=8,bg="#4caf50",fg="white",command=self.add).grid(row=0,column=0,padx=5)
        tk.Button(btn_frame,text="Update",width=8,bg="#2196f3",fg="white",command=self.update).grid(row=0,column=1,padx=5)
        tk.Button(btn_frame,text="Delete",width=8,bg="#f44336",fg="white",command=self.delete).grid(row=0,column=2,padx=5)
        tk.Button(btn_frame,text="Clear",width=8,bg="#9e9e9e",fg="white",command=self.clear).grid(row=0,column=3,padx=5)

        search=tk.Frame(form,bg="#1e1e1e"); search.grid(row=5,column=0,columnspan=2,pady=5)
        tk.Label(search,text="Search by Name:",bg="#1e1e1e",fg="white").grid(row=0,column=0)
        self.search_entry=tk.Entry(search,width=15); self.search_entry.grid(row=0,column=1,padx=5)
        tk.Button(search,text="Search",width=8,bg="#ff9800",fg="white",command=self.search).grid(row=0,column=2,padx=5)
        tk.Button(search,text="Show All",width=8,bg="#607d8b",fg="white",command=self.load).grid(row=0,column=3,padx=5)

        right=tk.Frame(root,bg="#1e1e1e"); right.pack(side=tk.RIGHT,padx=20,pady=10,fill=tk.BOTH,expand=True)
        tk.Label(right,text="Student Records",bg="#1e1e1e",fg="white").pack(anchor="w")

        self.listbox=tk.Listbox(right,width=50,height=18,bg="#111",fg="white")
        self.listbox.pack(side=tk.LEFT,fill=tk.BOTH,expand=True)
        self.listbox.bind("<<ListboxSelect>>",self.select)

        scroll=tk.Scrollbar(right); scroll.pack(side=tk.RIGHT,fill=tk.Y)
        self.listbox.config(yscrollcommand=scroll.set); scroll.config(command=self.listbox.yview)

        self.ensure()
        self.load()

    def ensure(self):
        if not os.path.exists(FILE_NAME):
            with open(FILE_NAME,"w",newline="") as f:
                csv.writer(f).writerow(["roll","name","class","email"])

    def read(self):
        with open(FILE_NAME,"r") as f:
            return list(csv.DictReader(f))

    def write(self,data):
        with open(FILE_NAME,"w",newline="") as f:
            w=csv.writer(f); w.writerow(["roll","name","class","email"])
            for d in data: w.writerow([d["roll"],d["name"],d["class"],d["email"]])

    def get(self):
        vals=[e.get().strip() for e in self.entries]
        return vals

    def clear(self):
        for e in self.entries: e.delete(0,"end")
        self.listbox.selection_clear(0,"end")

    def load(self):
        self.listbox.delete(0,"end")
        for d in self.read():
            self.listbox.insert("end",f"{d['roll']} | {d['name']} | {d['class']} | {d['email']}")

    def add(self):
        roll,name,cls,email=self.get()
        if not all([roll,name,cls,email]):
            messagebox.showerror("Error","Fill all fields"); return
        data=self.read()
        if any(d["roll"]==roll for d in data):
            messagebox.showerror("Error","Roll exists"); return
        data.append({"roll":roll,"name":name,"class":cls,"email":email})
        self.write(data); self.load(); self.clear(); messagebox.showinfo("OK","Added")

    def select(self,e):
        if not self.listbox.curselection(): return
        d=self.read()[self.listbox.curselection()[0]]
        vals=[d["roll"],d["name"],d["class"],d["email"]]
        for e,v in zip(self.entries,vals):
            e.delete(0,"end"); e.insert(0,v)

    def update(self):
        roll,name,cls,email=self.get()
        data=self.read()
        found=False
        for d in data:
            if d["roll"]==roll:
                d["name"]=name; d["class"]=cls; d["email"]=email; found=True
        if not found: messagebox.showerror("Error","Roll not found"); return
        self.write(data); self.load(); messagebox.showinfo("OK","Updated")

    def delete(self):
        roll=self.entries[0].get().strip()
        data=self.read()
        new=[d for d in data if d["roll"]!=roll]
        if len(new)==len(data): messagebox.showerror("Error","Roll not found"); return
        self.write(new); self.load(); self.clear(); messagebox.showinfo("OK","Deleted")

    def search(self):
        q=self.search_entry.get().strip().lower()
        self.listbox.delete(0,"end")
        for d in self.read():
            if q in d["name"].lower():
                self.listbox.insert("end",f"{d['roll']} | {d['name']} | {d['class']} | {d['email']}")

if __name__=="__main__":
    root=tk.Tk()
    StudentManagementApp(root)
    root.mainloop()
