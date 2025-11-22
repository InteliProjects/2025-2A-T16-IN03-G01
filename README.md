# Inteli - Institute of Technology and Leadership

<p align="center">
<a href= "https://www.inteli.edu.br/"><img src="assets/inteli.png" alt="Inteli - Institute of Technology and Leadership" border="0"></a>
</p>

# OnTrack

## Pathfinders

## :student: Team Members: 
- <a href="https://www.linkedin.com/in/aira-mel-76325734a/">Aira Mel Bezerra Souza</a>
- <a href="https://www.linkedin.com/in/alicedevens/">Alice Devens Carvalho</a>
- <a href="https://www.linkedin.com/in/augustin-regnouf-de-vains/">Augustin Regnouf de Vains</a>
- <a href="www.linkedin.com/in/caua-pirilo">Cauã Pirilo Asquino</a>
- <a href="https://www.linkedin.com/in/felipelisak/">Felipe Karpovas Lisak</a>
- <a href="https://www.linkedin.com/in/lucas-michel-pereira-1a338734b/">Lucas Michel Pereira</a> 
- <a href="https://www.linkedin.com/in/pietro-alkmin/">Pietro Alkmin</a>
- <a href="https://www.linkedin.com/in/stefanne-soares/">Stefanne Soares</a>

## :teacher: Faculty:
### Supervisor 
- <a href="https://www.linkedin.com/in/juliastateri/">Julia Stateri</a>
### Instructors
- <a href="https://www.linkedin.com/in/bruna-mayer/">Bruna Mayer Costa</a>
- <a href="https://www.linkedin.com/in/egondaxbacher/">Egon Daxbacher</a>
- <a href="https://www.linkedin.com/in/filipe-gon%C3%A7alves-08a55015b/">Filipe Gonçalves</a> 
- <a href="https://www.linkedin.com/in/henrique-mohallem-paiva-6854b460/">Henrique Mohallem Paiva</a>
- <a href="https://www.linkedin.com/in/thaisneubauer/">Thais Rodrigues Neubauer</a> 

## 📝 Description

&emsp; This project aims to develop a predictive model for preventive maintenance of the fleet of Fadel Transportes e Logística Ltda., a company that operates in road transportation, urban distribution, internal logistics, and shipping, serving clients such as Mercado Livre, Leroy Merlin, Souza Cruz, Pepsico, and Minalba. The proposal stems from the need to reduce the occurrence of unscheduled mechanical breakdowns, which directly impact productivity, reliability, and operating costs.<br><br>&emsp; The predictive model will be developed based on the analysis of historical vehicle maintenance and operation data, identifying patterns and trends that precede failures in specific components. Based on these predictions, it will be possible to perform preventive replacement of parts, avoiding secondary damage and reducing unexpected downtime.<br><br>&emsp; The implementation of this project seeks not only to optimize maintenance planning but also to extend the lifespan of equipment and reduce costs for emergency repairs. Furthermore, the results are expected to contribute to strategic decision-making in fleet management, enabling more efficient prioritization of interventions. Therefore, this project aligns with the demand for solutions that integrate data analysis and logistics, favoring the continuity and reliability of the company's operations.

<b>Link to demo video:</b> <a href="https://youtu.be/RJWbZdkJsqI">https://youtu.be/RJWbZdkJsqI</a>

## 📁 Project Structure

Explanation of project root main folders and files:

- <b>readme.md</b>: this file serves as a general guide and explanation of the project (the one you're reading now).

- <b>assets</b>: contains all images and media used in the notebooks and documentation.

- <b>documents</b>: contains all project-related documents are stored here.

- <b>notebooks</b>: contains all Jupyter Notebooks created for project development.

## 💻 Running the Project

### Requirements

The project requires the following Python libraries:
- pandas
- numpy
- matplotlib
- seaborn
- scikit-learn
- ploty
- pyarrow
- shap
- pickle
- streamlit
- pathlib

You will also need:
- Python 3.7 or higher
- (Recommended) Visual Studio Code (VS Code) with the Python extension installed

### Running the Notebooks Locally (VS Code)

1. **Install Python and VS Code**  
   - Download and install [Python](https://www.python.org/downloads/).
   - Download and install [Visual Studio Code](https://code.visualstudio.com/).
   - Install the **Python extension** for VS Code.

2. **Clone the repository**
   ```bash
   git clone https://github.com/Inteli-College/2025-2A-T16-IN03-G01.git
   ```

3. **Install required libraries**  
   Open a terminal and run:
   ```bash
   pip install pandas numpy matplotlib seaborn scikit-learn ploty pyarrow shap pickle streamlit pathlib
   ```

4. **Open the notebook in VS Code**  
   - Launch VS Code and open the project folder.
   - Open the desired `.ipynb` notebook file.
   - Run cells using the built-in Jupyter support.

5. **Dataset Upload**  
   - Place your `.xlsx` file in the project directory `notebooks/DATA/FILE-NAME.xlsx`.

### Running the Notebooks in Google Colab

1. **Open the notebook in Colab**  
   - Go to [Google Colab](https://colab.research.google.com/).
   - Upload the notebook file.

2. **Install required libraries**  
   Colab usually has most of these libraries pre-installed, but you can ensure they’re available by running:
   ```python
   !pip install pandas numpy matplotlib seaborn scikit-learn ploty pyarrow shap pickle streamlit pathlib
   ```

3. **Upload .xlsx file to the Colab environment**
   - Select your `.xlsx` file from your computer.

> [!IMPORTANT]
> If you do not save a copy of the notebook to your own Google Drive, it will not be possible to save any changes made in the Colab environment. Make sure to use **File > Save a copy in Drive** before working on the notebook.

### Starting the Dashboard

&emsp; To start the dashboard, you need to have the previous mentioned libraries installed and run the command bellow:

```
streamlit run notebooks/streamlit/FadelApp.py
```

&emsp; Now you can access [http://localhost:8501](http://localhost:8501) to upload your `.csv` file and see the data in the dashboard.

## 🗃 Release History

* 0.5.0 - 10/09/2025  
    * [sprint 5] Launch of the initial version of the predictive model along with its documentation.
* 0.4.0 - 09/26/2025  
    * [sprint 4] Evaluation between different predictive models
* 0.3.0 - 09/12/2025  
    * [sprint 3] Data processing and early version of the predictive model
* 0.2.0 - 08/29/2025  
    * [sprint 2] Initial data exploration and creation of hypotheses
* 0.1.0 - 08/15/2025  
    * [sprint 1] Documentation of the business context understanding

## 📋 License

<img style="height:22px!important;margin-left:3px;vertical-align:text-bottom;" src="https://mirrors.creativecommons.org/presskit/icons/cc.svg?ref=chooser-v1"><img style="height:22px!important;margin-left:3px;vertical-align:text-bottom;" src="https://mirrors.creativecommons.org/presskit/icons/by.svg?ref=chooser-v1"><p xmlns:cc="http://creativecommons.org/ns#" xmlns:dct="http://purl.org/dc/terms/"><a property="dct:title" rel="cc:attributionURL" href="https://github.dev/Intelihub/Template_M3">OnTrack</a> by [Inteli](https://www.inteli.edu.br/), [Aira Mel Bezerra Souza](https://www.linkedin.com/in/aira-mel-76325734a/), [Alice Devens Carvalho](https://www.linkedin.com/in/alicedevens/), [Augustin Regnouf de Vains](https://www.linkedin.com/in/augustin-regnouf-de-vains/), [Cauã Pirilo Asquino](www.linkedin.com/in/caua-pirilo), [Felipe Karpovas Lisak](https://www.linkedin.com/in/felipelisak/), [Lucas Michel Pereira](https://www.linkedin.com/in/lucas-michel-pereira-1a338734b/), [Pietro Alkmin](https://www.linkedin.com/in/pietro-alkmin/), [Stefanne Soares](https://www.linkedin.com/in/stefanne-soares/)
 is licensed under <a href="http://creativecommons.org/licenses/by/4.0/?ref=chooser-v1" target="_blank" rel="license noopener noreferrer" style="display:inline-block;">Attribution 4.0 International</a>.</p>
