# PICO
Pipeline for Interpretable Classification on Omics

## Description
The PICO is a tool to apply machine learning algorithms to omics datasets. The goal is to extract the most important features because they are potential novel biomarkers.
The interface is made to be easy to use and intuitive even for those with small to nonexistant experience in programming and AI.

More generally, it is a tool to apply interpretable machine learning algorithms to tabular data. It focuses on analyzing the features selected by the models.

## The documentation
You can find the documentation [here](https://elinaff.github.io/PICO/).
It explains how to use PICO but also how it works.

## Related works

| Tools | Splits | FAIR | Crossover studies | Agnostic Features | Balancing | Classification designs | Accessible | Interpretability |
|-------|--------|------|-------------------|-------------------|-----------|------------------------|------------|------------------|
| PICO (our tool)| +++ | +++ | +++ | +++ | ++ | +++ | ++ | +++ |
| CRANK-MS | + | No | No | No | No | No | + | + |
| SPARSENN (meta_matching_tool) | + | No | No | + | No | No | + | - |
| AutoXAIOmics | No | No | No | No | +++ | + | No | + |
| MetaboAnalyst | - | - | + | ++ | - | - | +++ | +++ |
| ExplainerDashboard | No | + | - | - | - | - | + | ++ |
| LipidSig | No | No | No | No | No | No | +++ | + |
| 3D Intelligenes | No | +++ | No | ++ | No | No | +++ | ++ |
| OmicLearn | + | + | No | No | No | No | +++ | +++ |


Splits  
: +++ : yes, variable, with statistics supporting decision, ++ : option not present in literature, +: yes, fixed number.

FAIR   
: +++ : implementation of at least one concept in each FAIR ``letter", also built to facilitate research collaborations while maintaining privacy of data, ++ : option not present in literature, + : implement minimum FAIR principles OR support for research collaborations.

Crossover studies  
: +++ : handling pairing of variable number of samples, ++ : option not present in literature, + : handling pairing of two samples only (minimal way of supporting pairing).

Agnostic features  
: +++ : analyze important features across splits and algorithms, ++ : analyze important features across algorithms, + : analyze important features across splits.

Balancing  
: +++ : multiple methods of balancing (oversampling, undersampling, synthetic data, etc), ++ : one method of balancing, + : option not present in literature.

Classification Design  
: +++ : Support creating multiple custom designs for binary classification, ++ : option not present in literature, + : support only one design.

Accessible  
: +++ : visual interface for computing and results, ++ : visual just for results, no need ML knowledge, + : need ML knowledge.

Interpretability  
: +++ : pure interpretability, focus on using it for features selection, ++ :  XAI like SHAP of LIME, plus a little bit of importances, + : only XAI.



## Authors and contributors
 - [Élina Francovic-Fontaine](https://github.com/ElinaFF)
 - [Vincent Primpied](https://github.com/le-smog)
 - [Vincent Vilain](https://github.com/VincentVilain)
 - [Gabriel Leclerc](https://github.com/PandaGab)
 - [Thierry Moszkowicz](https://github.com/ThierryAM)
 - [Mathieu Bazinet](https://github.com/MathieuBazinet)
 - [Thibaud Godon](https://github.com/thibgo)
 - [Pier-Luc Plante](https://github.com/plpla)
 - [Baptiste Bauvin](https://github.com/babau1)
 - [Louis-Philippe Vignault](https://scholar.google.com/citations?user=QXye6lEAAAAJ&hl=fr)

## Disclaimer
PICO is still in development. If you encounter any issue or have any suggestion, feel free to contact us at [elina.francovic-fontaine.1@ulaval.ca](mailto:elina.francovic-fontaine.1@ulaval.ca). Or you can leave an issue [here](https://github.com/ElinaFF/PICO/issues) with the tag "bug".

## For developers
### Setup

Clone the project with :
```shell
git clone https://github.com/ElinaFF/PICO.git
```

It is recommanded to setup a virtual environment. When it's done, use your isolated python and install `pico` package locally and in editable mode with :
```shell
python -m pip install -e ".[dev]"
```

### Collaborative development
The entire development process has been done following Python development guidelines. Similarly, we adhered to scikit-learn's developer recommendations and provided code understandable to any user familiar with the domain. Therefore, PICO could become an asset for the research community. Collaborative development ensures that the improvement directions are the ones needed by the user-base.

