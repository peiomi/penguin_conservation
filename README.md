Penguin Conservation Tracking
=============================

> *** FYI, this is my first start to finish backend application project done on my own, I have no background in marine biology or any sort of research in wildlife, this was just a topic I was interested in when brainstorming what kind of database to create. The point of this project was to learn how to use Python ORM and build a backend application from scratch. ***
>
> Understanding and tracking the biodiversity of penguin habitats such as populations, climate change effects, the effects human activity has in the region, availibility of food sources, and breeding habits helps paint a better picture of the conservation status of each species of penguin.
>
> This model was created with the idea of an opensource database for penguinologists in mind. Penguin conservation is a global effort, so any resource in which data could be shared by researchers worldwide is crucial.


##### How did the projects design evolve overtime?

I first saw this as just a data storage application for researchers to use personally, then I thought it would cooler if it were a little more Reddit-like where everyone could access the information, but only qualified researchers could add to it. So I implemented a User model that requires a license number to be able to be created, and a Post model so researchers not only can upload their data, but also post research papers on their own interpretion of the raw data stored in the Biodiversity model. 

##### ORM or Raw SQL?

I went with ORM because not only was it described to me as the industry standard, it was the comparison with Python OOP that helped me understand entities and realtionships in the first place. I also saw it as an opportunity to get more practice with using Python classes.

##### Are there future implementaions? 

I will need to do more research on how to implement GPS tracking on populations being tracked via GPS i.e. how to use POINT datatype thats constantly changing and how to create endpoints that allows users to add and to view the tracking data on a map.

As it currently stands, this application doesn't actually verify credentials - but once I understand how to cross refrence from a seperate database, this could be feature. 
