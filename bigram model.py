import torch
import torch.nn as nn
import torch.nn.functional as F

text = open('/Users/divayagarwal/Desktop/VS code/Chatgpt/input.txt', 'r').read()


#__________________________________________________________________________________
batch_size = 32
block_size = 128
max_iters = 5000
eval_interval = 500
lr = 3e-4
n_embd = 384
eval_interations = 200
n_head = 6
n_layer = 6
dropout = 0.2
device = torch.device('cpu')
print(f'deivce using {device}' )
#____________________________________________________________________________________

chars = sorted(list(set(text)))
vocab_size = len(chars)

stoi = {s:i for i,s in enumerate(chars)}
itos = {i:s for i,s in enumerate(chars)}

encode = lambda s: [stoi[c] for c in s]
decode = lambda l: ''.join([itos[i] for i in l])
#_____________________________________________________________________________________

data = torch.tensor(encode(text), dtype = torch.int64)
data.shape, data.dtype

n = int(0.9 * len(data))
train = data[:n]
test = data[n:]

#_____________________________________________________________________________________

def create_batch(split):
  data = train if split == 'train' else test
  ix = torch.randint(0,len(data)-block_size, (batch_size,))
  x = torch.stack([data[i:i+block_size] for i in ix])
  y = torch.stack([data[i+1: i+1+block_size] for i in ix])
  return x.to(device),y.to(device)

#_________________________________________________________________________

class Head(nn.Module):
    def __init__(self, head_size):
        super().__init__()
        self.key = nn.Linear(n_embd, head_size, bias = False)
        self.query = nn.Linear(n_embd, head_size, bias = False)
        self.value = nn.Linear(n_embd, head_size, bias = False)
        self.register_buffer('tril',torch.tril(torch.ones(block_size, block_size)))
        self.dropout = nn.Dropout(dropout)
        
    def forward(self, x):
        B,T,C = x.shape
        k = self.key(x)
        q = self.query(x)
        v = self.value(x)
        wei = q @ k.transpose(-2, -1) * C ** -0.5 #(B,T,C) @ (B,C,T) --> (B,T,T)
        
        wei = wei.masked_fill(self.tril[:T, :T]== 0, float('-inf'))
        wei = F.softmax(wei, dim= -1)
        wei = self.dropout(wei)
        
        out = wei @ v # (B,T,T) @ (B,T,C) ---> (B,T,C)
        
        return out
        
    

class multiheadattention(nn.Module):
    def __init__(self, num_heads, head_size):
        super().__init__()
        self.heads = nn.ModuleList([Head(head_size) for _ in range (num_heads)])
        self.proj = nn.Linear(n_embd, n_embd)
        self.dropout = nn.Dropout(dropout)
        
    def forward(self,x):
        out = torch.cat([h(x) for h in self.heads], dim = -1)
        out = self.dropout(self.proj(out))
        return out 



class feedforward(nn.Module):
    def __init__(self, n_embd):
        super().__init__()
        self.net = nn.Sequential(
            nn.Linear(n_embd, 4 * n_embd),
            nn.ReLU(),
            nn.Linear(4 * n_embd, n_embd),
            nn.Dropout(dropout)
        )

    def forward(self, x):
        return self.net(x)
    
class block(nn.Module):
    def __init__(self, n_embd,n_heads):
        super().__init__()
        head_size = n_embd//n_heads
        self.sa = multiheadattention(n_heads, head_size)
        self.ffwd = feedforward(n_embd)
        self.l1 = nn.LayerNorm(n_embd)
        self.l2 = nn.LayerNorm(n_embd)
        
    def forward(self, x):
        x = x + self.sa(self.l1(x)) # residual netowkrs
        x = x + self.ffwd(self.l2(x)) # residual networks
        return (x)
        

class bigramlanguagemodel(nn.Module):
    
    def __init__(self):
        super().__init__()
        self.token_embedding = nn.Embedding(vocab_size, n_embd)
        self.pos_embedding = nn.Embedding(block_size, n_embd)
        self.blocks = nn.Sequential(*[block(n_embd, n_heads=n_head) for _ in range (n_layer)])
        self.ln_f = nn.LayerNorm(n_embd)
        self.lm_head = nn.Linear(n_embd, vocab_size)
        

    def forward(self, idx, target = None):
        B,T = idx.shape
        tok_emb = self.token_embedding(idx) # (B,T,C)
        pos_emb = self.pos_embedding(torch.arange(T, device = idx.device))
        x = tok_emb + pos_emb
        x = self.blocks(x)
        x = self.ln_f(x)
        logits = self.lm_head(x) # (B,T, n_embd)
        
        
        if target is None:
            loss = None
            
        else:
            b,t,c = logits.shape
            logits = logits.view(b*t,c)
            target = target.view(b*t)
            loss = F.cross_entropy(logits, target)
            
        return logits, loss
    
    
    def generate(self, idx, max_new_tokens):
        for _ in range (max_new_tokens):
            
            idx_cond = idx[:, -block_size:]
            
            logits, loss = self(idx_cond)

            logits = logits[:, -1, :]

            probs = F.softmax(logits, dim = 1)

            id_next = torch.multinomial(probs, num_samples = 1)
            idx = torch.cat((idx, id_next), dim = 1)

        return idx

        
    
m = bigramlanguagemodel().to(device)

optimizer = torch.optim.AdamW(m.parameters(), lr)

for steps in range (max_iters):
  xb, yb = create_batch('train')
  logits, loss = m(xb, yb)
  optimizer.zero_grad(set_to_none = True)
  loss.backward()
  optimizer.step()
  print(loss.item())



idc = torch.zeros((1,1), dtype = torch.long).to(device)
print(decode(m.generate(idc,1000)[0].tolist()))
