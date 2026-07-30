from tkinter import *
from tkinter import ttk, messagebox
import json
import urllib.request
import urllib.error
from datetime import datetime

API_KEY = "59f2b057535375f3d7a00b5e726918a7"  # keep in separate file ideally

def data_get():
    city = city_name.get()
    if city == "":
        messagebox.showwarning("Input Error", "Please enter/select a city name")
        return

    try:
        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
        try:
            with urllib.request.urlopen(url) as response:
                data = json.load(response)
        except urllib.error.HTTPError as http_err:
            try:
                error_data = json.loads(http_err.read().decode())
                message = error_data.get("message", str(http_err))
            except Exception:
                message = str(http_err)
            messagebox.showerror("Error", f"City '{city}' not found!\n{message}")
            return

        if int(data.get("cod", 0)) != 200:
            messagebox.showerror("Error", f"City '{city}' not found!")
            return

        w_label1.config(text=data["weather"][0]["main"])
        wb_label1.config(text=data["weather"][0]["description"].capitalize())
        temp_label1.config(text=f"{data['main']['temp']} °C")
        feels_label1.config(text=f"{data['main']['feels_like']} °C")
        hum_label1.config(text=f"{data['main']['humidity']} %")
        wind_label1.config(text=f"{data['wind']['speed']} km/h")
        pres_label1.config(text=f"{data['main']['pressure']} hPa")
        country_label1.config(text=f"{data['sys']['country']}")
        time_label1.config(text=datetime.fromtimestamp(data["dt"]).strftime('%Y-%m-%d %H:%M:%S'))

    except Exception as e:
        messagebox.showerror("Error", f"Something went wrong!\n{e}")


# Main Window
win = Tk()
win.title("Weather App")
win.config(bg="lightblue")
win.geometry("600x700")

# Heading
name_label = Label(win, text="🌤 Weather Application 🌤", 
                   font=("Arial", 25, "bold"), bg="lightblue", fg="darkblue")
name_label.pack(pady=20)

city_name = StringVar()
com = ttk.Combobox(win, textvariable=city_name, 
                   values=["Mumbai","Delhi","Bangalore","Chennai","Kolkata","Pune","Goa","Jaipur"],
                   font=("Arial", 15))
com.pack(pady=10, ipady=5, ipadx=5)

done_button = Button(win, text="CHECK WEATHER", font=("Arial", 15, "bold"), 
                     bg="yellow", fg="black", command=data_get)
done_button.pack(pady=10, ipadx=10, ipady=5)

# Results Frame
frame = Frame(win, bg="white", bd=3, relief="groove")
frame.pack(pady=20, padx=20, fill="both", expand=True)

labels = [
    ("Weather", "w_label1"),
    ("Description", "wb_label1"),
    ("Temperature", "temp_label1"),
    ("Feels Like", "feels_label1"),
    ("Humidity", "hum_label1"),
    ("Wind Speed", "wind_label1"),
    ("Pressure", "pres_label1"),
    ("Country", "country_label1"),
    ("Last Update", "time_label1")
]

for i, (text, var) in enumerate(labels):
    Label(frame, text=text, font=("Arial", 15, "bold"), 
          bg="white", anchor="w").grid(row=i, column=0, sticky="w", padx=10, pady=10)
    lbl = Label(frame, text="", font=("Arial", 15), 
                bg="white", fg="darkgreen", anchor="w")
    lbl.grid(row=i, column=1, sticky="w", padx=10, pady=10)
    globals()[var] = lbl  # dynamically assign label references

win.mainloop()
