---
type: Paper Section
title: "3.1.2 Real world scenarios (part 2 of 3)"
description: "Sparks of AGI, 3 Coding › 3.1 From instructions to code › 3.1.2 Real world scenarios (part 2 of 3), p. 25."
tags: [sparks-of-agi]
paper: "Sparks of Artificial General Intelligence: Early experiments with GPT-4"
section_path: ["3 Coding", "3.1 From instructions to code", "3.1.2 Real world scenarios"]
pages: [25, 25]
part: [2, 3]
sources:
  - id: pdf
    resource: "../../../data/raw/AGI.pdf#page=25"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4, p. 25"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# 3.1.2 Real world scenarios (part 2 of 3)

*Sparks of Artificial General Intelligence: Early experiments with GPT-4 › 3 Coding › 3.1 From instructions to code › 3.1.2 Real world scenarios · p. 25*

[p. 25]

Deep Learning. Writing code for deep learning requires knowledge of mathematics, statistics, and familiarity with frameworks and libraries such as PyTorch, TensorFlow, Keras, etc. In Figure 3.4 we ask both GPT-4 and ChatGPT to write a custom optimizer module, a task that can be challenging and error-prone even for human deep learning experts. We give these models a natural language description, which includes a sequence of non-trivial operations such as applying SVD, truncating a matrix spectrally at the top-k and top-2k eigenvalues, normalizing the top-k truncated matrix using the F-norm of the top-2k truncated matrix, applying momentum and weight decay. These instructions are not spelled out in complete detail, e.g., “apply momentum on Gk” requires “deep learning common sense”. It is important to note that this particular optimizer does not exist in the literature or on the internet, and thus the models cannot have it memorized, and must instead compose the concepts correctly in order to produce the code.

GPT-4 vs ChatGPT
Prompt:
I want to write a customized optimizer in pytorch, the optimizer should do:
1. the parameters for the optimizer is learning rate, momentum ,weigth decay, d_dim, k and factor alpha
2. the optimizer goes through each parameter in the network, and then
-- Get the gradient of this parameter, reshape it to 2D by looping through the dimensions, and keeping the dimension whose actual
dimension (shape) is equal to d_dim, do an SVD decomposition of the parameter so W = U\Sigma V.
-- Keep the top k singular vectors of W, so we get a new matrix W_k = U \Sigma_k V.
-- Keep the top 2k singular vectors of W, so we get a new matrix W_{2k} = U \Sigma_{2k} V.
-- Normalize W_k according to the momentum of the F-norm of W_{2k}.
-- Truncate each coordinate of W_k to the top alpha percentile of all the coordinates, in absolute value.
-- Apply momentum on W_k, and then update the network parameters using this momentum.
-- Apply weight decay.
ChatGPT:
GPT-4:
def step(self):
def step(self):
for group in self.param_groups:
for group in self.param_groups:
for p in group['params']:
for p in group['params']:
if p.grad is None:
if p.grad is None:
continue
continue
grad = p.grad.data
grad = p.grad.data
grad = grad.reshape(-1, grad.shape[-1]) # reshape to 2D
reshape grad to 2D
grad_2d = grad.reshape(-1, group['d_dim'])
SVD decomposition
SVD decomposition
u, s, v = torch.svd(grad)
U, S, V = torch.svd(grad_2d)
keep top k singular vectors
G_k = U[:, :group['k']] @ torch.diag(S[:group['k']]) @
Keep top k and 2k singular vectors
k = group['k']
V[:, :group['k']].T
u_k = u[:,:k]
keep top 2k singular vectors
s_k = s[:k]
G_2k = U[:, :2*group['k']] @ torch.diag(S[:2*group['k']])
v_k = v[:,:k]
@ V[:, :2*group['k']].T
u_2k = u[:,:2*k]
normalize G_k
s_2k = s[:2*k]
G_k /= torch.norm(G_2k, p=2)
v_2k = v[:,:2*k]
truncate G_k
threshold = torch.quantile(torch.abs(G_k),
Normalize according to momentum of F-norm of G_2k
group['alpha'])
grad_k = u_k @ torch.diag(s_k) @ v_k.t()
G_k[torch.abs(G_k) < threshold] = 0
norm_2k = s_2k.norm()
apply momentum
grad_k = grad_k * group['momentum'] / norm_2k
if 'momentum_buffer' not in group:
group['momentum_buffer'] = torch.zeros_like(G_k)
Truncate to top alpha percentile
group['momentum_buffer'] = group['momentum'] *
alpha = group['alpha']
group['momentum_buffer'] + G_k
percentile = grad_k.abs().flatten().kthvalue(int(alpha *
update parameters
grad_k.numel()))
p.data.add_(-group['lr'] * group['momentum_buffer'])
grad_k[grad_k.abs() < percentile] = 0
apply weight decay
if group['weight_decay'] != 0:
Apply weight decay
p.data.add_(-group['weight_decay'] * group['lr'],
p.data.add_(-group['lr'], grad_k + group['weight_decay']
p.data)
* p.data)

Figure 3.4: GPT-4 vs ChatGPT at implementing a customized Pytorch optimizer module. We highlight the astuteness of GPT-4 vs the mistake by ChatGPT at ‘applying momentum’.

While both models produce syntactically valid code, only GPT-4’s response largely matches the instructions, while it forgets to ‘loop through the dimensions’ and to ‘normalize Gk according to the momentum’ where the instructions happen to be particularly vague. In comparison, ChatGPT makes a rather fatal mistake at applying momentum (highlighted in red) in addition. Note that applying momentum in PyTorch is a non-trivial task that requires storing and reading a moving average into and from a separate state buffer.

## Links

- Previous part: [3.1.2 Real world scenarios (part 1)](/papers/sparks-of-agi/3-1-2-real-world-scenarios-part-1.md)
- Continues in: [3.1.2 Real world scenarios (part 3)](/papers/sparks-of-agi/3-1-2-real-world-scenarios-part-3.md)
- Paper overview: [Sparks of Artificial General Intelligence: Early experiments with GPT-4](/papers/sparks-of-agi/overview.md)
