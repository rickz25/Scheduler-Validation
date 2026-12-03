from tkinter import *
from PIL import ImageTk, Image
from tkinter import messagebox
from tkinter.font import Font
from ischedule import schedule, run_loop
import win32event, win32api, winerror, time, threading, configparser, logging, subprocess, sys

def preventDuplicateApp():
    print("SchedulerValidation started. Running single instance...")
mutex_name = "Global\\SchedulerValidation_SingleInstance"
hMutex = win32event.CreateMutex(None, False, mutex_name)

if win32api.GetLastError() == winerror.ERROR_ALREADY_EXISTS:
    print("Another instance of SchedulerValidation is already running.")
    sys.exit(0)

# --- Run your app ---
preventDuplicateApp()

# Create and configure logger
logging.basicConfig(filename="Logs/unoLog/logs.log",
                    format='%(asctime)s %(message)s',
                    filemode='w')
logger = logging.getLogger()
logger.setLevel(logging.DEBUG)

# set colours
bg_color = "#f24f00"
fg_color = "#2A1C06"
title_color = "white"
fg_color_result = "#CBCFCB"
fg_color_text = "#686C68"

config = configparser.ConfigParser()
config.read(r'settings/config.txt') 
Path =  config.get('validation_config', 'tms_ayala_api_path')
title =  config.get('validation_config', 'title')

scheduleStart =  config.get('validation_config', 'schedule_start')


if scheduleStart == "":
    scheduleStart=5
else:
   scheduleStart = int(scheduleStart)

clearCacheTrigger =  int(config.get('validation_config', 'clearCache_trigger'))
# Path to your batch file
batch_file = r"settings\clearCache.bat"

#Manual send
def manual_upload():
	try:
		# Run the batch file
		subprocess.run(
			[batch_file],
			shell=True,
			creationflags=subprocess.CREATE_NO_WINDOW
		)
		
		# Run the PHP Artisan command
		proc = subprocess.Popen(f"cd {Path} && php artisan schedule:run", shell=True, stdin=subprocess.PIPE, stdout=subprocess.PIPE)
		out, err = proc.communicate()
		if err==None:
			load_frame1('Running...')
			messagebox.showinfo('Success', 'Started manually!')
		else:
			messagebox.showerror('Error', err)
			raise ValueError(err)
	except ValueError as ve:
		logger.exception("Exception occurred: %s", str(ve))
		
#Auto clear cache
def auto_clear_cache():
	try:
		# Run the batch file
		subprocess.run(
			[batch_file],
			shell=True,
			creationflags=subprocess.CREATE_NO_WINDOW
		)
		logger.exception("Clear Cache tms_ayala_api: %s", "Success")
	except ValueError as ve:
		logger.exception("Error on clear cache: %s", str(ve))

#schedule start
def schedule_start():
	try:
		process = subprocess.Popen(f"cd {Path} && php artisan schedule:run", shell=True, stdin=subprocess.PIPE, stdout=subprocess.PIPE)
		output, error = process.communicate()
		if error==None:
			load_frame1('Running...')
		else:
			raise ValueError("Error Started.")
	except ValueError as ve:
		logger.exception("Exception occurred: %s", str(ve))

def clear_widgets(frame):
    # select all frame widgets and delete them
    for widget in frame.winfo_children():
        widget.destroy()


def load_frame1(param):
    clear_widgets(frame1)
    # stack frame 2 above frame 1
    frame1.tkraise()
    button = Button(frame1, text='Manual Run',font=buttonFont, width=12, bg="#999999", highlightthickness=0, bd=0, fg="white", cursor="hand2", command=lambda:manual_upload())
    button.grid(row=6, column=1, pady=2,padx=119,sticky=W)
    label=Label(frame1, text=param,fg=title_color,font=titleFont, bg=bg_color)
    label.place(relx=0.5, rely=0.5, anchor=CENTER)
        
# initiallize app with basic settings
root = Tk()
root.title(title)
# root.iconphoto(False, PhotoImage(file='assets/icon/ayalalogo.png'))
root.iconbitmap('assets/icon/icon1.ico')
# root.iconbitmap('assets/icon/icon8.ico')
root.eval("tk::PlaceWindow . center")
root.configure(background=bg_color)
root.geometry('360x200')

image = Image.open("assets/icon/bottom_logo.png")
 
# Resize the image using resize() method
resize_image = image.resize((100, 50))

version = Label(root, text='v1.3.3',bg=bg_color,fg="white")
version.grid(row=1, column=1,sticky='e')
 
img = ImageTk.PhotoImage(resize_image)
 
# create label and add resize image
label1 = Label(image=img,bg=bg_color)
label1.image = img
label1.grid(row=1, column=0,pady=1, padx=10, sticky=W)

# load custom fonts
titleFont = Font(
    family="arial",
    size=12,
    weight="bold"
)
buttonFont = Font(
    family="arial",
    size=11,
    
)
labelFont = Font(
    family="arial",
    size=12,
    
)
resultFont = Font(
    family="arial",
    size=12,
    
)
normalFont = Font(
    family="arial",
    size=12,
    
)

# create a frame widgets
frame1 = Frame(root, bg=bg_color)
root.grid_rowconfigure(0, weight=1)
root.grid_columnconfigure(0, weight=1)

# place frame widgets in window
frame1.grid(row=0, column=0, sticky="nsew")

# load the first frame
load_frame1('Not started.')

##Schedule cron job
try:
	schedule(schedule_start, interval=scheduleStart)  # every 2 seconds
	schedule(auto_clear_cache, interval=clearCacheTrigger)  # every 30 minutes

	def check_schedule():
		while True:
			run_loop()
			time.sleep(1)

	threading.Thread(target=check_schedule, daemon=True).start()
except Exception as e:
   logger.error('Error at %s', 'Scheduler', exc_info=e)

# Uncomment the following lines to measure the time taken for the script to run
# start_time = time.time()

logging.getLogger('ischedule').setLevel(logging.WARNING)

def minimizeWindow():
    root.withdraw()
    root.overrideredirect(False)
    root.iconify()

def disable_event():
    pass

root.resizable(False, False)
root.protocol("WM_DELETE_WINDOW", minimizeWindow)

# run app
root.mainloop()