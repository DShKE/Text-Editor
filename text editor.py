import tkinter as tk
from tkinter import ttk
from tkinter import filedialog

root=tk.Tk()

def editfile():
    editinp.delete("1.0", "end")
    raisee(editframe)
    titlelabel.config(text=f"now editing {filepath}")
    try:
        with open(filepath, "r") as f:
            editinp.insert("1.0", f.read())
    except:
        pass

def createfiledir(): #submit button on file naming
    global filepath
    filepath=f"{dirpath}/{nameinpfield.get()}.txt"
    editfile()

def savefile(): #save button
    with open(filepath, "w") as f:
        f.write(editinp.get("1.0", "end"))

def raisee(x):
    for i in root.winfo_children():
        if i != x:
            i.pack_forget()
    x.pack(fill="both", expand=True)

def openfile(): #open button
    global filepath
    filepath=filedialog.askopenfilename(title="Select a File", filetypes=[("txt files only", "*.txt")])
    if filepath:
        editfile()

def selectdir(): #create button
    global dirpath
    dirpath=filedialog.askdirectory(title="Select a Directory")
    if dirpath:
        raisee(inpframe)
        
        



frame1=tk.Frame(root)
editframe=tk.Frame(root)
inpframe=tk.Frame(root)

tk.Grid.rowconfigure(frame1, 0, weight=1)
tk.Grid.rowconfigure(frame1, 1, weight=1)
tk.Grid.columnconfigure(frame1, 0, weight=1)
tk.Grid.columnconfigure(frame1, 1, weight=1)

tk.Grid.rowconfigure(editframe, 2, weight=1)
tk.Grid.columnconfigure(editframe, 0, weight=1)

editframe.grid_rowconfigure(1, weight=1)
editframe.grid_columnconfigure(0, weight=1)
editframe.grid_columnconfigure(2, weight=1)


openfilebutton=tk.Button(frame1, text="Open File", command=openfile)
introtext=tk.Label(frame1, text="Welcome to r&w", font=("Arial", 20))
introtext.grid(row=0, column=0, columnspan=2, sticky="nsew")
selectdirbutton=tk.Button(frame1, text="create file", command=selectdir)
selectdirbutton.grid(row=1, column=0, sticky="nsew", pady=(0, 10), padx=(20, 10))
openfilebutton.grid(row=1, column=1, sticky="nsew", pady=(0, 10), padx=(10, 20))
promptlabel=tk.Label(inpframe, text="enter file name")
promptlabel.pack(fill="both", expand=True)
nameinpfield=tk.Entry(inpframe, justify="center")
nameinpfield.pack(fill="both", expand=True)
submitnamebutton=tk.Button(inpframe, text="Submit", command=createfiledir)
submitnamebutton.pack(fill="both", expand=True)
titlelabel=tk.Label(editframe)
titlelabel.grid(row=0, column=0)
editinp=tk.Text(editframe)
editinp.grid(row=1, column=0, columnspan=3, rowspan=2, sticky="nsew")
savebutton=tk.Button(editframe, text="save", command=savefile)
savebutton.grid(row=0, column=1)
backbutton=tk.Button(editframe, text="back", command=lambda: raisee(frame1))
backbutton.grid(row=0, column=2)

vscrollbar = ttk.Scrollbar(editframe, orient='vertical', command=editinp.yview)
vscrollbar.grid(row=1, column=3, rowspan=2, sticky='ns')
hscrollbar = ttk.Scrollbar(editframe, orient='horizontal', command=editinp.xview)
hscrollbar.grid(row=3, column=0, columnspan=3, sticky='ew')
editinp.config(yscrollcommand=vscrollbar.set)
editinp.config(xscrollcommand=hscrollbar.set)

frame1.pack(fill="both", expand=True)
root.update()
root.minsize(800,400)

root.mainloop()
