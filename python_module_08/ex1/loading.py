# curl -sSL https://install.python-poetry.org | python3 -
try:
    import pandas       # data manipulation  # pandas
    import requests     # fetch data from APIs  # requests
    import matplotlib   # plotting library  # matplotlib
    import numpy        # numerical operations  # numpy

    print("\nLOADING STATUS: Loading programs...\n")  # status message

    print("Checking dependencies:")  # checking libs
    print(f"[OK] {pandas.__name__} ({pandas.__version__}) - Data manipulation ready")  # pandas check
    print(f"[OK] {requests.__name__} ({requests.__version__}) - Network access ready")  # requests check
    print(f"[OK] {matplotlib.__name__} ({matplotlib.__version__}) - Visualization ready")  # matplotlib check
    print()  # spacer

    url = "https://jsonplaceholder.typicode.com/todos"  # API endpoint  # sample API

    response = requests.get(url)  # GET request  # fetch API data
    data_json = response.json()   # convert to JSON  # parse API
    print(f"Fetched {len(data_json)} data points from API")  # info message

    data = pandas.DataFrame(data_json)  # JSON → DataFrame  # pandas
    data_small = data.head(50)  # take first 50 rows  # lightweight

    summary = data_small.groupby("userId")["id"].count()  # count todos per user  # pandas analysis
    print("\nSimple analysis (number of todos per userId):")  # analysis header
    print(summary)  # print summary  # output

    from matplotlib import pyplot  # import pyplot for plotting  # matplotlib.pyplot

    pyplot.figure(figsize=(6, 3))  # figure size small & light  # plotting
    pyplot.bar(summary.index, summary.values, color='green')  # bar chart  # visualization
    pyplot.title("Matrix Data Simulation from API")  # plot title  # visualization
    pyplot.xlabel("User ID")  # x-axis label  # visualization
    pyplot.ylabel("Number of Todos")  # y-axis label  # visualization
    pyplot.tight_layout()  # adjust layout  # visualization
    pyplot.savefig("matrix_analysis.png", dpi=80)  # save plot  # lightweight PNG
    pyplot.close()  # close figure  # cleanup

    print("\nAnalysis complete!")  # finished message
    print("Results saved to: matrix_analysis.png")  # output location

except ModuleNotFoundError as e:
    print(e)  # print missing library  # error handling