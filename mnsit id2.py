import tkinter as tk
from PIL import Image, ImageTk
import numpy as np
import tensorflow as tf
from tkinter import messagebox, simpledialog
import PIL.ImageDraw as ImageDraw
import os


mnist_path = '/Users/divayagarwal/Desktop/Enviorment/mnist_model.keras'
custom_data_path = '/Users/divayagarwal/Desktop/Enviorment/custom_mnist_data.npz'


(x, y), (_, _) = tf.keras.datasets.mnist.load_data()
x, y = x / 255.0, y / 255.0  # Normalize


if os.path.exists(custom_data_path):
    with np.load(custom_data_path) as data:
        x_custom = data['x']
        y_custom = data['y']
else:
    x_custom = np.empty((0, 28, 28))
    y_custom = np.empty((0,))


model = tf.keras.models.load_model(mnist_path)



def retrain_model(img_pred, label_digit):
    global x_custom, y_custom

    img_pred = img_pred.squeeze().reshape(1, 28, 28)

    x_custom = np.concatenate([x_custom, img_pred])
    y_custom = np.concatenate([y_custom, [label_digit]])


    np.savez(custom_data_path, x=x_custom, y=y_custom)


    x_train_new = np.concatenate([x, x_custom])
    y_train_new = np.concatenate([y, y_custom])

    print(f"Training on total samples: {x_train_new.shape[0]}")

    # Retrain
    model.fit(x_train_new, y_train_new, epochs=1, batch_size=32)
    model.save(mnist_path)


# --- GUI ---
class interface():
    def __init__(self, root):
        self.screen_height = root.winfo_screenheight()
        self.screen_width = root.winfo_screenwidth()

        root.geometry("280x280")

        self.canvas = tk.Canvas(root, width=self.screen_width, height=self.screen_height, bg='black')
        self.canvas.pack()

        self.img = Image.new("RGB", (self.screen_width, self.screen_height), color="Black")

        self.x_set = set()
        self.y_set = set()

        self.canvas.bind("<B1-Motion>", self.paint)
        self.canvas.bind("<ButtonRelease-1>", self.predict_func)
        self.canvas.bind("<Button-1>", self.reset_func)

        self.last_x, self.last_y = None, None

    def reset_func(self, event):
        self.x_set.clear()
        self.y_set.clear()
        self.img = Image.new("RGB", (self.screen_width, self.screen_height), color="Black")

    def paint(self, event):
        x, y = event.x, event.y

        self.x_set.add(x)
        self.y_set.add(y)

        if self.last_x is not None and self.last_y is not None:
            self.canvas.create_line(self.last_x, self.last_y, x, y, fill="white", width=8, smooth=True,
                                    capstyle="round")
            draw = ImageDraw.Draw(self.img)
            draw.line((self.last_x, self.last_y, x, y), fill="white", width=8)

        self.last_x, self.last_y = x, y

    def predict_func(self, event):
        self.last_x, self.last_y = None, None

        if not self.x_set or not self.y_set:
            return

        pa = 80  # Padding

        x_min = max(min(self.x_set) - pa, 0)
        x_max = min(max(self.x_set) + pa, self.screen_width)
        y_min = max(min(self.y_set) - pa, 0)
        y_max = min(max(self.y_set) + pa, self.screen_height)

        cropped = self.img.crop((x_min, y_min, x_max, y_max))
        cropped = cropped.resize((28, 28)).convert("L")

        img_pred = np.array(cropped).astype('float32') / 255.0
        img_pred = img_pred.reshape((1, 28, 28, 1))

        prediction = model.predict(img_pred)
        predicted_digit = np.argmax(prediction)

        print(f"Predicted: {predicted_digit}")

        is_correct = messagebox.askyesno("Is this correct?", f"Predicted digit {predicted_digit}")

        if not is_correct:
            self.ask(img_pred)
        else:
            messagebox.showinfo("Correct", "Prediction is correct!")

        self.reset_func(None)

    def ask(self, img_pred):
        user_input = simpledialog.askinteger("Input", "Please enter the correct digit:")
        if user_input is not None and 0 <= user_input <= 9:
            retrain_model(img_pred, user_input)
            messagebox.showinfo("Model Updated", "The model has been updated with the correct digit!")


# --- Run App ---
root = tk.Tk()
interface = interface(root)
root.mainloop()
