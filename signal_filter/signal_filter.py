import numpy as np
from matplotlib import pyplot as plt

#Time axis:
#What is the difference between a Python list and a NumPy array when you do x * 2?
#Python (list): repeat the same list twice
#NumPy (array): multiply by 2 for each element
#Which Matplotlib function saves the plot as a file?
#plt.savefig('plot.png')

t=np.linspace(0,2,200)
print(t.shape, t[0], t[-1])
# Prediction: (200,) 0.0 2.0

# Noisy signal: a sine wave with random noise added:
# There is no loop. How does "clean+niose" add 200 pairs of values together?
# The adding is done by NumPy: clean and noise are both arrays of the same shape (200,), so they are added element-wise.

# In np.random.normal(0, 0.3, t.size), what do 0, 0.3 and t.size mean?
#0 (loc) = mean, the centre of the noise. The noise is equal above and below zero
#0.3 (scale) = standard deviation, how big the noise usually is. Most values fall between −0.3 and +0.3.
#t.size = how many random numbers to make (200), one for each time point.

#If you run the script twice, will raw[:5] show the same numbers? Why?
#No. Each run gives new random numbers, like a real sensor where the noise is never the same twice.

clean=np.sin(2*np.pi*t) #Hz sine wave, 2 cycles in 2 seconds
noise=np.random.normal(0, 0.3, t.size) # random noise
raw= clean+noise # add noise to the clean signal
rng= np.random.default_rng(seed=42) # create a random number generator with a fixed seed    

print(raw[:5]) # print the first 5 values of the raw signal 
print(clean[:5]) # print the first 5 values of the clean signal
#Prediction: 5 random numbers, each between -0.3 and +0.3 of the clean signal value at that time point.

# Moving-avaerage filter ( the main part of the assignment):
# What will print(kernel) show? Why is every value the same?
# It will show an array of 10 values, each equal to 0.1. 
# This is because the kernel is defined as np.ones(10)/10, which creates an array of ones and divides each element by 10, resulting in a uniform kernel for averaging.

# What happens if you add up all the values in kernel? Why does that matter?
# The sum of all values in kernel will be 1.0. 
# This matters because it ensures that the moving average filter preserves the overall amplitude of the signal, preventing it from being scaled up or down.

# What shape will filtered have?
# The shape of filtered will be (200,), the same as the input signal raw.

window = 10
kernel = np.ones(window)/window # moving average kernel
filtered=np.convolve(raw, kernel, mode='same') # apply the moving average filter to the raw signal

print(kernel) # print the kernel values
print(filtered.shape) # print the shape of the filtered signal
# Prediction: (200,)

# Plot and save the results:
# What does alpha=0.5 do? Why use it on raw?
# The alpha parameter controls the transparency of the plotted line.
# Using alpha=0.5 on the raw signal makes it semi-transparent, allowing the clean and filtered signals to be more visible in comparison.

# Look at the first and last few points of the filtered line. Do they look right? Why not? (Hint: what does the window average at t = 0?)
# The first and last few points of the filtered line may not look right because the moving average filter uses a window of 10 points.
# At the edges (t=0 and t=199), there are not enough points to fill the window, leading to edge effects where the average is computed with fewer points, resulting in less accurate filtering at the boundaries.

plt.plot(t, raw, label="raw", alpha=0.5)
plt.plot(t, filtered, label="filtered")

plt.xlabel("time(s)")
plt.ylabel("value")

plt.title("Moving average filter (window=10)")

plt.legend()
plt.savefig("raw_vs_filtered.png") # save the plot as a PNG file
plt.show() # display the plot

# Experiment with the window:
# How much noise is left?
# The amount of noise left in the filtered signal depends on the size of the moving average window. A larger window will smooth out more noise, but it may also distort the signal by averaging over more points. 
# Conversely, a smaller window will retain more of the original signal's characteristics but may leave more noise.

# How high are the peaks? (Clean peak = 1.0)
# The height of the peaks in the filtered signal will generally be lower than the clean signal's peak of 1.0 due to the averaging effect of the moving average filter.

# why does a bigger window give a smoother line but lower peaks?
# A bigger window gives a smoother line because it averages over more points, which reduces the impact of random fluctuations (noise) in the signal.
# However, this averaging also reduces the amplitude of the peaks because it includes more surrounding points that may be lower than the peak value, leading to a lower overall peak height in the filtered signal.