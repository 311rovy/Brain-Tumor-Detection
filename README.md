
<div align="center">    
 
# Brain Tumor Detection

<a href="https://www.python.org/"><img src="https://img.shields.io/badge/python-3.11-or?logo=python" alt="python"></a>
<a href="https://opencv.org/"><img src="https://img.shields.io/badge/OpenCV-3.5.11-or?logo=OpenCV" alt="OpenCV"></a>
<a href="https://streamlit.io/"><img src="https://img.shields.io/badge/streamlit-latest-or?logo=Streamlit" alt="Streamlit"></a>
 
</div>


This project is my personal implementation of a dual-approach methodology to optimize the accuracy and efficiency of brain tumor detection from MRI and CT scan images. The first approach uses the Haar Cascade algorithm for rapid tumor detection through feature-based cascading classifiers. The second approach integrates Convolutional Neural Networks (CNNs) to identify tumors in the images. When a tumor is detected, the system uses OpenCV to segment and outline the affected region. This approach combines traditional machine learning and deep learning techniques to improve detection quality and diagnostic reliability. This repository has been refreshed recently for personal project use and ongoing development.

Fresh update: this version is prepared as a clean, personal repository snapshot with improved project presentation and modernized documentation.

![webapp](img/seg_result.jpg)



## Dataset
------------------------------------
![Dataset](img/dataset.jpg)

The dataset used in this project is the Brain MRI Images for Brain Tumor Detection Br35H. The dataset can be downloaded from the following [link](https://www.kaggle.com/datasets/ahmedhamada0/brain-tumor-detection)

## Setup
------------------------------------

Clone your repository
```
git clone <your-repository-url>
```
Install the required packages
```
cd <your-repository-folder>
pip install -r requirements.txt
```


## Usage
------------------------------------

To run the project, execute the following command:
```
streamlit run main.py
```

## Contributing

Contributions are what make the open source community such an amazing place to be learn, inspire, and create. Any contributions you make are **greatly appreciated**.

1. Fork the Project
2. Create your Feature Branch (`git checkout -b feature/AmazingFeature`)
3. Commit your Changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the Branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request


<!-- LICENSE -->
## License

This project is distributed under the MIT License. See the [LICENSE](LICENSE) file for more information.


## Thank you
