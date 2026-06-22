import pandas as pd

df = pd.read_csv("C:\\Omkar\\Courses\\Coursera Self Driving Specialisation\\3. Visual Perception for Self-Driving Cars\\work\\module6\\data\\segmentation\\1.dat", delimiter=r"\s+")  # change delimiter if needed
df.to_csv("output_seg.csv", index=False)