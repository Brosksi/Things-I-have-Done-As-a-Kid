import tkinter as tk
from tkinter import Canvas
import tensorflow as tf
from PIL import ImageDraw, Image
import numpy as np
from tkinter import messagebox
import torch
import torch.nn as nn
import torch.nn.functional as F


path = '/Users/divayagarwal/Desktop/Enviorment/mnist_model.keras'



class Logic:
    def __init__(self, root):
        self.canvas = Canvas(root, width = 280, height = 280, bg = 'black')
        self.canvas.pack()
        
        self.img = Image.new('RGB', (280, 280), color = "black")
        
        self.clear_button = tk.Button(root, text = 'Clear', command = self.clear)
        self.clear_button.pack()
        
        self.predict_button = tk.Button(root, text = 'predict', command = self.predict)
        self.predict_button.pack()
        
        self.canvas.bind("<B1-Motion>", self.paint)
        self.canvas.bind("<ButtonRelease-1>", self.reset)
        
        self.last_x = None
        self.last_y = None
        
    def clear(self):
        self.canvas.delete("all")
        self.img = Image.new('RGB', (280, 280), color = "black")
        
        self.last_x = None
        self.last_y = None
        self.predicton = None
            
    def paint(self, event):
       
        x, y = event.x, event.y
         
        if self.last_x and self.last_y:    
            self.canvas.create_line(self.last_x, self.last_y,x, y, fill = "white", width = 8, capstyle = "round", smooth = True)
            self.draw = ImageDraw.Draw(self.img)
            self.draw.line((self.last_x, self.last_y, x, y), fill = "white", width = 8)
            
        self.last_x = x
        self.last_y = y
            
    def reset(self, event):
        
        self.last_x = None
        self.last_y = None
        
    def predict (self):
        
        class VAEencoder (nn.Module):
            def __init__(self, latent_dims, input_dims, hidden_dims):
                super().__init__()
                self.l1 = nn.Linear(input_dims, hidden_dims)

                self.l_mu = nn.Linear(hidden_dims, latent_dims)

                self.l_log_var = nn.Linear(hidden_dims, latent_dims)

            def forward(self, x):
                    x = x.view(x.size(0),-1)
                    h = F.relu(self.l1(x))
                    mu = self.l_mu(h)
                    log_var = self.l_log_var(h)

                    return mu,log_var


        class VAEdecoder (nn.Module):
            def __init__(self, latent_dims, input_dims, hidden_dims):
                super().__init__()
                self.l1 = nn.Linear(latent_dims, hidden_dims)
                self.l2 = nn.Linear(hidden_dims, hidden_dims)
                self.l3 = nn.Linear(hidden_dims, input_dims)

            def forward(self, z):
                h = F.relu(self.l1(z))
                h = F.relu(self.l2(h))
                x_recon = torch.sigmoid(self.l3(h))

                return x_recon


        class Vae (nn.Module):
            def __init__(self, latent_dims, input_dims, hidden_dims):
                super().__init__()
                self.encode = VAEencoder(latent_dims, input_dims, hidden_dims)
                self.decode = VAEdecoder(latent_dims, input_dims, hidden_dims)

            def reparametrize (self, mu, log_var):
                std = torch.exp(0.5*log_var)
                epsilon = torch.randn_like(std)
                z = mu + std * epsilon 
                return z

            def forward(self, x):
                mu, log_var = self.encode(x)
                z = self.reparametrize(mu, log_var)
                x_recon = self.decode(z)

                return x_recon, mu, log_var
                

        class VAEloss (nn.Module):
            def __init__(self):
                super().__init__()

            def forward (self, x, x_recon, mu, log_var):
                x = torch.clamp(x, 0., 1.)
                x_recon = torch.clamp(x_recon, 0., 1.)

                x = x.view(x.size(0), -1)
                x_recon = x_recon.view(x_recon.size(0), -1)

                reconstruction_loss = F.binary_cross_entropy(x_recon, x, reduction = 'sum')
                kl_loss = -0.5 * torch.sum(1+log_var - mu.pow(2) - log_var.exp())

                total_loss = reconstruction_loss + kl_loss

                return total_loss, reconstruction_loss, kl_loss
            

        vae = Vae(latent_dims = 32, input_dims = 784, hidden_dims = 128)
        loss = VAEloss()
        vae.load_state_dict(torch.load( "/Users/divayagarwal/Desktop/Enviorment/vae_using_pytorch.pth"))
        vae.eval()
    # Load the image    
        
        
        self.img = self.img.resize((28,28))
        
        self.img = self.img.convert('L')    
        
        self.img = np.array(self.img).astype('float32')/255.0
            
        self.img = self.img.reshape((1,28,28))
        
        x_tensor = torch.tensor(self.img, dtype=torch.float32)
        
        def check_is_blank():
            img_array = np.array(self.img)
            return np.all(img_array == 0)

        if check_is_blank():
            messagebox.showinfo("Prediction", "Please draw a digit")
            return
        
        with torch.no_grad():
            x_recon, mu, log_var = vae((x_tensor))
            total_loss, reconstruction_loss, kl_loss = loss(x_tensor, x_recon, mu, log_var)
            
            
            
            if reconstruction_loss.item() > 165:
                messagebox.showinfo("Prediction", f"The predicted digit is an anomaly")
                
            
            else:
                self.img = self.img.reshape((1,28,28,1))
                    
                model = tf.keras.models.load_model(path)
                    
                prediction = model.predict(self.img)
                print(prediction)
                predicted_digit = np.argmax(prediction)
                messagebox.showinfo("Prediction", f"The predicted digit is {predicted_digit}")
        
    
root = tk.Tk()
logic = Logic(root)
tk.mainloop()
