# power-bi-relationship-directed-graphs
Power BI Relationships - Force Directed Graphs
> Renders a Power BI data model as an interactive graph in a browser

# About

When saving a Power BI report as a .pbip project, a `relationships.tmdl` file is generated under the `ReportName.SemanticModel/definition` folder. 

![Power BI data model](examples/pbi_relationships.png)

This .tmdl file can be converted to a json file, then rendered as a force directed graph in a browser.

![Force directed graph](examples/pbi_relationships_ds3.gif)

# How to use

With a `relationships.tmdl` file saved in the same folder, the `relationships.py` file can be run to generate a `graph.json` file under a `files` subfolder.

With the `index.html` file in the same location as the `files` folder containing the `graph.json` file, open up command prompt/terminal, navigate to the folder containing `index.html` and run:

```
python -m http.server
```

Open up the localhost server in a browser to view the graph. This is needed in order for the `graph.json` file to be accessed, as trying to open the `index.html` file locally will block it as a Cross-Origin Request.

Alternatively, uncomment/update the `var graph` section of the `index.html` page and open it locally.

# Possible future ideas
- [ ] Auto-colour fact and dimension tables
- [ ] Verify how inactive relationships are generated and rendered
- [ ] Have tables with list of columns browsable on the side