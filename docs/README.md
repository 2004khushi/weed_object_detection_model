Weed Detection using YOLOv9

[Khushi Goyal]  (22BCE10740)

1. Overview

This project presents a complete, working machine learning model for weed detection in agricultural fields. The solution uses the YOLOv9 object detection model, fine-tuned on a custom dataset, to accurately identify and localize weeds. The model achieves a mean Average Precision (mAP) of over 80%, demonstrating its effectiveness for precision agriculture applications.

2. Project Structure

The repository is organized according to the required submission guidelines:

MLProjectName/
├── src/
│   ├── train.py
│   └── predict.py
├── data/
│   ├── data.yaml
│   ├── train/
│   ├── valid/
│   └── test/
├── models/
│   └── best.pt
├── docs/
│   ├── README.md
│   └── report.pdf
├── output/
│   └── (sample prediction images)
└── requirements.txt
3. Setup and Installation

This project requires a Python environment with specific libraries. It is highly recommended to use a virtual environment to manage dependencies.

Create and Activate Virtual Environment:

Bash
conda create -n weed_env python=3.10
conda activate weed_env
Install Dependencies:
All required libraries are listed in requirements.txt. Install them using the following command:

Bash
pip install -r requirements.txt
This will install ultralytics and other necessary packages.

4. Dataset

The model was trained on the "Weed detection Computer Vision Model" dataset from Roboflow Universe. The dataset and its annotations were downloaded in YOLOv9 format and placed in the data/ directory.

Dataset Link: [Insert the Roboflow link to the project here]

Note: If the dataset is not included in the ZIP file due to size, please download it from the link above and place it in the data/ folder.

5. Usage

5.1. Training the Model

The train.py script fine-tunes the YOLOv9 model on the custom weed detection dataset. Due to the computational intensity, it is recommended to run this script on a machine with a GPU (e.g., using Google Colab).

Command:

Bash
python src/train.py
Note: The training code is set up to find the data.yaml file at data/data.yaml relative to the project root. If using Google Colab, you must adjust the path to your mounted Drive. The script will save the best-performing model weights to models/best.pt.

5.2. Making Predictions

Once the model is trained, the predict.py script can be used to perform inference on new images. The script will load the trained best.pt model and save the output with bounding boxes to the output/ directory.

Command:

Bash
python src/predict.py
Note: You may need to edit the predict.py file to specify the exact image you wish to test.

6. Results

The trained YOLOv9 model achieved a mAP@50 of >80% on the validation dataset, as logged during the training process. This metric indicates a high level of accuracy for both identifying weeds and localizing them correctly.