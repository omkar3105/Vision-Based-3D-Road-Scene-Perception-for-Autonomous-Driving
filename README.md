# Vision-Based 3D Road Scene Perception for Autonomous Driving

This repository contains my completed Coursera project for **Visual Perception for Self-Driving Cars**. The project focuses on **computer vision and perception post-processing** using RGB images, depth maps, semantic segmentation, and 2D object detections.

The main objective is to extract actionable scene understanding from road images by estimating **drivable space**, **ego-lane boundaries**, and **minimum obstacle distance**.

## Project Overview

This project is best positioned as a **vision-based perception pipeline** rather than a simulator or controls project. It combines depth processing, semantic segmentation post-processing, lane geometry extraction, and detection validation to interpret urban driving scenes.

## Key Features

- Projected depth-image pixels into 3D camera-frame coordinates using the intrinsic camera matrix.
- Estimated the road ground plane from segmented road pixels using **RANSAC-based plane fitting**.
- Detected lane boundaries from semantic segmentation outputs using **Canny edge detection** and **Probabilistic Hough Transform**.
- Merged and filtered lane-line candidates using **slope/intercept-based clustering** and geometric filtering.
- Validated 2D detections by cross-checking bounding boxes with semantic segmentation labels.
- Estimated minimum distance to obstacles using depth-based 3D projection inside each detection box.

## Methods Used

### 1. Depth to 3D Projection

Depth values were converted into 3D camera coordinates using the camera intrinsics:

```text
x = ((u - c_u) * z) / f_x
y = ((v - c_v) * z) / f_y
z = depth
```

This transforms image pixels into approximate 3D scene points for later geometry-based reasoning.

### 2. Drivable Space Estimation

Road pixels were first isolated from the semantic segmentation output. These road points were then projected into 3D and used to estimate the road surface as a ground plane:

```text
ax + by + cz + d = 0
```

A RANSAC-based fit was used to improve robustness against outliers.

### 3. Lane Boundary Detection

Lane-related segmentation classes were converted into a binary mask, followed by:

- Canny edge detection
- Probabilistic Hough line transform
- Horizontal-line filtering
- Slope/intercept-based merging
- Final ego-lane selection using lane midpoint proximity

### 4. Detection Filtering and Distance Estimation

Provided 2D object detections were filtered using semantic segmentation consistency checks. For each valid detection, the closest 3D point inside the bounding box was used to estimate the **minimum distance to impact**.

## Results

For the evaluated submission frame, the notebook produced:

```yaml
plane: [-0.0, 1.0, 0.02, -1.36]
lanes: [[1566.0, 960.0, 671.0, 484.0], [190.0, 960.0, 621.0, 484.0]]
min_distance: [7.01, 9.9]
```

These outputs correspond to:
- estimated road-plane coefficients,
- the final two ego-lane boundary lines,
- and obstacle distances of **7.01 m** and **9.90 m**.

## Repository Structure

```text
.
├── Environment Perception For Self-Driving Cars (solved).ipynb
├── Environment Perception For Self-Driving Cars - Learner - v1 - solved.ipynb
├── m6bk.py
├── read_dat.py
├── output.yaml
├── output.csv
├── output_seg.csv
└── README.md
```

## Technologies Used

- Python
- OpenCV
- NumPy
- Matplotlib
- Jupyter Notebook
- Computer Vision
- Semantic Segmentation Post-processing
- Depth Image Processing
- RANSAC Plane Fitting

## How to Run

```bash
pip install numpy opencv-python matplotlib jupyter
jupyter notebook "Environment Perception For Self-Driving Cars (solved).ipynb"
```

> Note: The original Coursera project data folders must be available in the expected `data/rgb`, `data/depth`, and `data/segmentation` paths for full execution.


## Project Note

This project was completed as part of the Coursera **Visual Perception for Self-Driving Cars** course. The dataset and starter framework were course-provided, while the implemented work focused on completing and validating the core perception functions in the notebook.
