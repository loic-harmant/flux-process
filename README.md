# CO₂ and CH₄ Flux Processing

This repository contains a Python script that calculates CO₂ and CH₄ fluxes from measurements stored in an Excel workbook. It then groups the results by date and crop type and creates plots of the mean fluxes.

## Results overview

### CO₂ fluxes over time

<img src="images/Evolution%20of%20CO2%20fluxes%20over%20time.png"
     alt="CO₂ fluxes over time"
     width="600">

### CH₄ fluxes over time

<img src="images/Evolution%20of%20CH4%20fluxes%20over%20time.png"
     alt="CH₄ fluxes over time"
     width="600">

### Flux calculation workbooks

The screenshots below show the Excel workbooks used as the input and output files.

![Screenshot of the Fluxes Excel workbook](images/Screenshot%20of%20Excel%20workbook_Fluxes.jpg)

![Screenshot of the Calc Fluxes Excel workbook](images/Screenshot%20of%20Excel%20workbook_Calc%20Fluxes.jpg)

## How it works

The `flux_program.py` script:

1. Reads the worksheets in the measurement workbook, `Fluxes.xlsx`.
2. Selects measurements between 60 and 120 seconds, then fits a line to the CO₂ and CH₄ time series when the measurement at 121 seconds is reached.
3. Calculates fluxes from the slope, chamber volume and chamber area, then writes the results to the `Calc fluxes` worksheet in `Calc Fluxes.xlsx`.
4. Calculates daily averages by crop type: perennial wheat (labelled `K`) and annual wheat (labelled `C`).
5. Creates plots of the mean CO₂ and CH₄ fluxes.

The physical constants (gas constant, pressure, chamber volume and area, temperature) are defined and documented at the top of the script. The displayed flux units are µmol·m⁻²·s⁻¹ for CO₂ and nmol·m⁻²·s⁻¹ for CH₄.

## Requirements

- Python 3
- The Python libraries listed in `requirements.txt` (`openpyxl`, `numpy`, `matplotlib`)
- The two input Excel workbooks, located in the directory from which the script is run:
  - `Fluxes.xlsx`, containing the measurement worksheets
  - `Calc Fluxes.xlsx`, containing a worksheet named `Calc fluxes`

The Excel workbooks are not included in this repository. In `Fluxes.xlsx`, the script expects the data to start on row 4, with time in seconds in column A, the measurement label in column B, CO₂ data in column C, and CH₄ data in column D.

## Installation and usage

Install the dependencies:

```bash
python -m pip install -r requirements.txt
```

Place the two required workbooks in the current directory, then run:

```bash
python flux_program.py
```

The script updates `Calc Fluxes.xlsx` and saves two plots in the current directory. The preview images in `images/` are files already included in the repository.

## Repository structure

```text
.
├── flux_program.py
├── requirements.txt
├── README.md
└── images/
    ├── Evolution of CO2 fluxes over time.png
    ├── Evolution of CH4 fluxes over time.png
    ├── Screenshot of Excel workbook_Calc Fluxes.jpg
    └── Screenshot of Excel workbook_Fluxes.jpg
```
## Data notice

The figures shown in this README were generated from measurement data provided by 
Lund University (Department of Physical Geography and Ecosystem Science) during my 
research technician internship (April–June 2025). The underlying raw data are **not** 
included in this repository and remain the property of Lund University. They may not 
be reused or redistributed without the University's prior permission.

## License

See [LICENSE](LICENSE) for license information.
