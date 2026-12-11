
import tkinter as tk
import requests as req
from PIL import Image, ImageTk
from io import BytesIO

API_key = "9adced7ddff5c6dc7f031455d3dec00e"
URL = "https://api.openweathermap.org/data/2.5/weather?"

app = tk.Tk()
app.geometry('550x680')
app.title('Weather Forecast')
app.configure(background='#2289F9')
app.option_add("*Font", "Arial 15")


def my_app(event):

    def my_weather_forecast_app(event):

        def repeat_1(event):

            text.pack_forget()
            entry_2.pack_forget()
            my_app(None)

        def repeat_2(event):

            text.pack_forget()
            temperature.pack_forget()
            entry_2.pack_forget()
            minimum_temperature.pack_forget()
            maximum_temperature.pack_forget()
            feels_like_temperature.pack_forget()
            pressure.pack_forget()
            humidity.pack_forget()
            wind_speed.pack_forget()
            tk_weather_forecast_picture.pack_forget()
            text_name_City.pack_forget()

            my_app(None)

        weather_forecast_URL = (
            req.get(
                f"{URL}appid={API_key}&q={entry_1.get()}&units=metric"
            )
        ).json()

        if weather_forecast_URL['cod'] != 200:

            entry_1.pack_forget()

            text.config(
                text="City not found\nPlease try again\nPress Enter to continue",
                padx=10,
                pady=10,
                bg="#2289F9",
                fg="white"
            )

            entry_2 = tk.Entry(
                app,
                bg='white',
                font=('Arial', 15),
                fg='black',
                justify='center'
            )
            entry_2.pack(pady=20, fill='x', padx=20)
            entry_2.bind('<Return>', repeat_1)

        elif weather_forecast_URL['cod'] == 200:

            entry_1.pack_forget()

            text.config(
                text="To change the city, press Enter below",
                font=("Arial", 17),
                padx=10,
                pady=10,
                bg="#2289F9",
                fg="white"
            )

            entry_2 = tk.Entry(
                app,
                bg='white',
                font=('Arial', 15),
                fg='black',
                justify='center'
            )
            entry_2.pack(pady=20, fill='x', padx=20)
            entry_2.bind('<Return>', repeat_2)

            text_name_City = tk.Label(
                app,
                text=weather_forecast_URL['name'],
                font=("Arial", 30),
                bg='#2289F9',
                fg='white'
            )
            text_name_City.pack()

            code_picture = weather_forecast_URL['weather'][0]['icon']
            address_picture = f"http://openweathermap.org/img/wn/{code_picture}@2x.png"
            picture = Image.open(BytesIO(req.get(address_picture).content))
            picture = picture.resize((150, 150))
            weather_forecast_picture = ImageTk.PhotoImage(picture)

            tk_weather_forecast_picture = tk.Label(
                app,
                image=weather_forecast_picture,
                bg='#2289F9'
            )
            tk_weather_forecast_picture.image = weather_forecast_picture
            tk_weather_forecast_picture.pack()

            if weather_forecast_URL['main']['temp'] >= 30:

                temperature = tk.Label(
                    app,
                    text=f"Temperature: {weather_forecast_URL['main']['temp']} °C",
                    font=("Arial", 15),
                    padx=20,
                    pady=10,
                    bg="#2289F9",
                    fg="#C62828"
                )
                temperature.pack()

            elif weather_forecast_URL['main']['temp'] <= 0:

                temperature = tk.Label(
                    app,
                    text=f"Temperature: {weather_forecast_URL['main']['temp']} °C",
                    font=("Arial", 15),
                    padx=20,
                    pady=10,
                    bg="#2289F9",
                    fg="#BFCCFF"
                )
                temperature.pack()

            else:

                temperature = tk.Label(
                    app,
                    text=f"Temperature: {weather_forecast_URL['main']['temp']} °C",
                    font=("Arial", 15),
                    padx=20,
                    pady=10,
                    bg="#2289F9",
                    fg="white"
                )
                temperature.pack()

            if weather_forecast_URL['main']['temp_min'] >= 30:

                minimum_temperature = tk.Label(
                    app,
                    text=f"Minimum Temperature: {weather_forecast_URL['main']['temp_min']} °C",
                    font=("Arial", 15),
                    padx=20,
                    pady=10,
                    bg="#2289F9",
                    fg="#C62828"
                )
                minimum_temperature.pack()

            elif weather_forecast_URL['main']['temp_min'] <= 0:

                minimum_temperature = tk.Label(
                    app,
                    text=f"Minimum Temperature: {weather_forecast_URL['main']['temp_min']} °C",
                    font=("Arial", 15),
                    padx=20,
                    pady=10,
                    bg="#2289F9",
                    fg="#BFCCFF"
                )
                minimum_temperature.pack()

            else:

                minimum_temperature = tk.Label(
                    app,
                    text=f"Minimum Temperature: {weather_forecast_URL['main']['temp_min']} °C",
                    font=("Arial", 15),
                    padx=20,
                    pady=10,
                    bg="#2289F9",
                    fg="white"
                )
                minimum_temperature.pack()

            if weather_forecast_URL['main']['temp_max'] >= 30:

                maximum_temperature = tk.Label(
                    app,
                    text=f"Maximum Temperature: {weather_forecast_URL['main']['temp_max']} °C",
                    font=("Arial", 15),
                    padx=20,
                    pady=10,
                    bg="#2289F9",
                    fg="#C62828"
                )
                maximum_temperature.pack()

            elif weather_forecast_URL['main']['temp_max'] <= 0:

                maximum_temperature = tk.Label(
                    app,
                    text=f"Maximum Temperature: {weather_forecast_URL['main']['temp_max']} °C",
                    font=("Arial", 15),
                    padx=20,
                    pady=10,
                    bg="#2289F9",
                    fg="#BFCCFF"
                )
                maximum_temperature.pack()

            else:

                maximum_temperature = tk.Label(
                    app,
                    text=f"Maximum Temperature: {weather_forecast_URL['main']['temp_max']} °C",
                    font=("Arial", 15),
                    padx=20,
                    pady=10,
                    bg="#2289F9",
                    fg="white"
                )
                maximum_temperature.pack()

            if weather_forecast_URL['main']['feels_like'] >= 30:

                feels_like_temperature = tk.Label(
                    app,
                    text=f"Feels Like: {weather_forecast_URL['main']['feels_like']} °C",
                    font=("Arial", 15),
                    padx=20,
                    pady=10,
                    bg="#2289F9",
                    fg="#C62828"
                )
                feels_like_temperature.pack()

            elif weather_forecast_URL['main']['feels_like'] <= 0:

                feels_like_temperature = tk.Label(
                    app,
                    text=f"Feels Like: {weather_forecast_URL['main']['feels_like']} °C",
                    font=("Arial", 15),
                    padx=20,
                    pady=10,
                    bg="#2289F9",
                    fg="#BFCCFF"
                )
                feels_like_temperature.pack()

            else:

                feels_like_temperature = tk.Label(
                    app,
                    text=f"Feels Like: {weather_forecast_URL['main']['feels_like']} °C",
                    font=("Arial", 15),
                    padx=20,
                    pady=10,
                    bg="#2289F9",
                    fg="white"
                )
                feels_like_temperature.pack()

            if 750 < weather_forecast_URL['main']['pressure'] < 2000:

                pressure = tk.Label(
                    app,
                    text=f"Pressure: {weather_forecast_URL['main']['pressure']} hPa",
                    font=("Arial", 15),
                    padx=20,
                    pady=10,
                    bg="#2289F9",
                    fg="white"
                )
                pressure.pack()

            elif (600 < weather_forecast_URL['main']['pressure'] <= 750) or (4000 > weather_forecast_URL['main']['pressure'] >= 2000):

                pressure = tk.Label(
                    app,
                    text=f"Pressure: {weather_forecast_URL['main']['pressure']} hPa",
                    font=("Arial", 15),
                    padx=20,
                    pady=10,
                    bg="#2289F9",
                    fg="#FFFF55"
                )
                pressure.pack()

            elif (350 < weather_forecast_URL['main']['pressure'] <= 600) or (8000 > weather_forecast_URL['main']['pressure'] >= 4000):

                pressure = tk.Label(
                    app,
                    text=f"Pressure: {weather_forecast_URL['main']['pressure']} hPa",
                    font=("Arial", 15),
                    padx=20,
                    pady=10,
                    bg="#2289F9",
                    fg="#C62828"
                )
                pressure.pack()

            elif (weather_forecast_URL['main']['pressure'] <= 350) or (weather_forecast_URL['main']['pressure'] >= 8000):

                pressure = tk.Label(
                    app,
                    text=f"Pressure: {weather_forecast_URL['main']['pressure']} hPa",
                    font=("Arial", 15),
                    padx=20,
                    pady=10,
                    bg="#2289F9",
                    fg="#111111"
                )
                pressure.pack()

            if 30 < weather_forecast_URL['main']['humidity'] < 60:

                humidity = tk.Label(
                    app,
                    text=f"Humidity: {weather_forecast_URL['main']['humidity']}%",
                    font=("Arial", 15),
                    padx=20,
                    pady=10,
                    bg="#2289F9",
                    fg="white"
                )
                humidity.pack()

            elif 80 > weather_forecast_URL['main']['humidity'] >= 60:

                humidity = tk.Label(
                    app,
                    text=f"Humidity: {weather_forecast_URL['main']['humidity']}%",
                    font=("Arial", 15),
                    padx=20,
                    pady=10,
                    bg="#2289F9",
                    fg="#FFFF55"
                )
                humidity.pack()

            elif weather_forecast_URL['main']['humidity'] >= 80:

                humidity = tk.Label(
                    app,
                    text=f"Humidity: {weather_forecast_URL['main']['humidity']}%",
                    font=("Arial", 15),
                    padx=20,
                    pady=10,
                    bg="#2289F9",
                    fg="#C62828"
                )
                humidity.pack()

            elif weather_forecast_URL['main']['humidity'] <= 30:

                humidity = tk.Label(
                    app,
                    text=f"Humidity: {weather_forecast_URL['main']['humidity']}%",
                    font=("Arial", 15),
                    padx=20,
                    pady=10,
                    bg="#2289F9",
                    fg="#111111"
                )
                humidity.pack()

            if weather_forecast_URL['wind']['speed'] <= 3:

                wind_speed = tk.Label(
                    app,
                    text=f"Wind Speed: {weather_forecast_URL['wind']['speed']} m/s",
                    font=("Arial", 15),
                    padx=20,
                    pady=10,
                    bg="#2289F9",
                    fg="white"
                )
                wind_speed.pack()

            elif 3 < weather_forecast_URL['wind']['speed'] <= 6:

                wind_speed = tk.Label(
                    app,
                    text=f"Wind Speed: {weather_forecast_URL['wind']['speed']} m/s",
                    font=("Arial", 15),
                    padx=20,
                    pady=10,
                    bg="#2289F9",
                    fg="#FFFF55"
                )
                wind_speed.pack()

            elif 6 < weather_forecast_URL['wind']['speed'] <= 10:

                wind_speed = tk.Label(
                    app,
                    text=f"Wind Speed: {weather_forecast_URL['wind']['speed']} m/s",
                    font=("Arial", 15),
                    padx=20,
                    pady=10,
                    bg="#2289F9",
                    fg="#FF8C00"
                )
                wind_speed.pack()

            elif 10 < weather_forecast_URL['wind']['speed'] <= 20:

                wind_speed = tk.Label(
                    app,
                    text=f"Wind Speed: {weather_forecast_URL['wind']['speed']} m/s",
                    font=("Arial", 15),
                    padx=20,
                    pady=10,
                    bg="#2289F9",
                    fg="#C62828"
                )
                wind_speed.pack()

            elif 20 < weather_forecast_URL['wind']['speed']:

                wind_speed = tk.Label(
                    app,
                    text=f"Wind Speed: {weather_forecast_URL['wind']['speed']} m/s",
                    font=("Arial", 15),
                    padx=20,
                    pady=10,
                    bg="#2289F9",
                    fg="#111111"
                )
                wind_speed.pack()

    text = tk.Label(
        app,
        text='Enter your city',
        font=("Arial", 17),
        padx=10,
        pady=10,
        bg="#2289F9",
        fg="white"
    )
    text.pack()

    entry_1 = tk.Entry(
        app,
        bg='white',
        font=('Arial', 15),
        fg='black',
        justify='center'
    )
    entry_1.pack(pady=20, fill='x', padx=20)
    entry_1.bind('<Return>', my_weather_forecast_app)


if __name__ == '__main__':

    my_app(None)
    app.mainloop()