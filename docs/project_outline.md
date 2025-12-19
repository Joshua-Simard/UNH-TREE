##### Scope:

A tool that collects and analyzes environmental data. This will be broken up by town. Data analyzed will include emissions data, energy consumption, and more data of that nature.





##### Stakeholders:

* Town officiates
* NE Citizens
* Colleges, environmental institutions, waste management facilities, etc





##### External Systems:

* Datasets
* DNS Resolution service (Probably Cloudflare)
* Domain Name registrar (Currently Namecheap, via unhtree.org)
* Server (Possibly self-hosted? Possibly Github Pages? Will review)





##### Data:

* Envirofacts Data Service API

  * How to use: https://www.epa.gov/enviro/envirofacts-data-service-api
  * Database metadata: https://enviro.epa.gov/envirofacts/metadata/model



* Toxics Release Inventory (TRI) (via Envirofacts)

  * U.S. EPA
  * 2023, constantly updated
  * https://catalog.data.gov/dataset/toxics-release-inventory-tri
  * Public Domain
  * Having been maintained since 1987, this dataset is quite large. It is already intended to inform decision making, so we feel it is quite dually in the scope of the project.
  * Example API request for NH: https://data.epa.gov/efservice/tri.tri_facility/zip_code/greaterThanEqual/03000/and/zip_code/lessThanEqual/03800/JSON



* Greenhouse Gas Emissions (GHG) (via Envirofacts)

  * U.S. EPA
  * 2023, constatly updated
  * https://www.epa.gov/enviro/greenhouse-gas-overview
  * Public Domain
  * This dataset began collecting data in 2010. Although not active for as long as the TRI, it contains essential data that should be a part of our app.
  * Example API request for NH: https://data.epa.gov/dmapservice/ghg.pub_dim_facility/state/equals/NH/join/ghg.pub_facts_subp_ghg_emission/json





##### Timeline:

###### Week 7

* Register Domain Name

  * Responsible: Joshua



* Analyze Datasets

  * Responsible: Ali, Joshua



###### Week 8

* Begin first iteration

  * Responsible: Ali, Joshua



* Draft UML documents

  * Responsible: Ali, Joshua



* Begin backend implementation

  * Responsible: Ali



###### Week 9

* Continue first iteration

  * Responsible: Ali, Joshua



* Refine UML

  * Responsible: Joshua



* Complete backend implementation

  * Responsible: Ali


###### Week 10

* Begin and complete second iteration

  * Responsible: Ali, Joshua



* Refine UML

  * Responsible: Ali



* Integrate backend with frontend

  * Responsible: Joshua



###### Weeks 11 & 12

* Begin and complete third iteration

  * Responsible: Ali, Joshua



* Refine UML

  * Responsible: Ali, Joshua



* Integrate admin screen

  * Responsible: Ali, Joshua
