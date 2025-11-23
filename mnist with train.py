


from tkinter import Tk, Canvas, Button, Label, simpledialog
from PIL import Image, ImageDraw, ImageTk
import numpy as np
import tensorflow as tf
from tensorflow import keras
import tkinter.messagebox as messagebox


model_path = '/Users/divayagarwal/Desktop/Enviorment/mnist_model.keras'
model = keras.models.load_model(model_path)

(x_train, y_train), (x_test, y_test) = tf.keras.datasets.mnist.load_data()
x_train, x_test = x_train / 255.0, x_test / 255.0

def retrain_model(new_digit, image_array):
    x_train_new = np.concatenate([x_train, image_array])
    y_train_new = np.concatenate([y_train, [new_digit]])
    
    model.fit(x_train_new, y_train_new, epochs=1, batch_size=32)
    model.save(model_path)

class DrawingApp:
    def __init__(self, root):
        
        self.root = root
        self.root.title("Drawing ")
        self.canvas = Canvas(root, width=280, height=280, bg="black")
        self.canvas.pack()
        
        self.predict_label = Label(root, text="Predicted: ", font=("Helvetica", 16), fg="white", bg="black")
        self.predict_label.pack()
        
        self.button_clear = Button(root, text="Clear", command=self.clear_canvas)
        self.button_clear.pack()
        
        self.predict_button = Button(root, text="Predict", command=self.predict)
        self.predict_button.pack()
        
        self.img = Image.new("L", (280, 280), color=0)
        self.draw = ImageDraw.Draw(self.img)
        self.last_x, self.last_y = None, None
        
        self.user_input_digit = None
        
        self.canvas.bind('<B1-Motion>', self.paint)
        self.canvas.bind('<ButtonRelease-1>', self.reset)
        
    def paint(self, event):
        x, y = event.x, event.y
        if self.last_x and self.last_y:
            self.canvas.create_line((self.last_x, self.last_y, x, y), fill="white", width=8,  capstyle="round", smooth = True)
            self.draw.line((self.last_x, self.last_y, x, y), fill=255, width=8)
            
        self.last_x, self.last_y = x, y
        
    def reset(self, event):
        self.last_x, self.last_y = None, None
        
    def clear_canvas(self):
        self.canvas.delete("all")
        self.img = Image.new("L", (280, 280), color=0)
        self.draw = ImageDraw.Draw(self.img)
        self.predict_label.config(text="Predicted: ")
        
    def resize_image(self, image):
        image = image.resize((28, 28), Image.Resampling.LANCZOS)
        return image
    
    def predict(self):
        try:
            img = self.resize_image(self.img)
            img_array = np.array(img)  # Convert image to a 2D array
            image_array = img_array / 255.0  # Normalize the values to range 0-1
            image_array = np.expand_dims(image_array, axis=0)  # Add batch dimension
            
            prediction = model.predict(image_array)
            digit = np.argmax(prediction)  # Get the predicted digit
            self.predict_label.config(text=f"Predicted: {digit}")
            
            is_correct = messagebox.askyesno("Is this correct?", f"Predicted digit: {digit}")
            if not is_correct:
                self.ask_for_correct_digit(image_array)
            else:
                messagebox.showinfo("Correct", "Prediction is correct!")
                self.clear_canvas()
            
        except Exception as e:
            messagebox.showerror("Error", f"Error during prediction: {e}")

    def ask_for_correct_digit(self, image_array):
        self.user_input_digit = simpledialog.askinteger("Correct Digit", "Please enter the correct digit:")
        if self.user_input_digit is not None:
            retrain_model(self.user_input_digit, image_array)
            messagebox.showinfo("Model Updated", "The model has been updated with the correct digit!")
            self.clear_canvas()

root = Tk()
DrawingApp(root)
root.mainloop()

