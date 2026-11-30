const node1 = document.getElementById("node1");
const node2 = document.getElementById("node2");
const node3 = document.getElementById("node3");

const foodbanks = {
    central: { 
        name: "Central Food Pantry",
        address: "110 Main Street",
        csz: "Dinkleberg, FL 33307" ,
        hours: "Monday - Friday, 9 AM - 5 PM",
        phonenumber: "(561) 536-2198"
    },

    northside: { 
        name: "Northside Food Pantry",
        address: "1405 Rocky Ridge Avenue" ,
        csz: "Dinkleberg, FL 33305",
        hours: "Monday - Friday, 8 AM - 4 PM",
        phonenumber: "(561) 933-7034"
    },

    westside: { 
        name: "Westside Food Pantry", 
        address: "5901 John F Kennedy Blvd",
        csz: "Dinkleberg, FL 33309",
        hours: "Monday - Thursday, 8:30 AM - 4:30 PM",
        phonenumber: "(561) 209-8812"
    }
}

// function for getting foodbank information when button/node is clicked
function clickFoodBank(foodbank) {
    document.getElementById("foodbankName").innerHTML = foodbank.name;
    document.getElementById("foodbankAddress").innerHTML = foodbank.address;
    document.getElementById("foodbankCSZ").innerHTML = foodbank.csz;
    document.getElementById("foodbankHours").innerHTML = foodbank.hours;
    document.getElementById("foodbankPhoneNumber").innerHTML = foodbank.phonenumber;
}


//makes nodes on map get information for specific food banks once clicked
node1.addEventListener("click", function() {
    clickFoodBank(foodbanks.central);
});

node2.addEventListener("click", function() {
    clickFoodBank(foodbanks.northside);
});

node3.addEventListener("click", function() {
    clickFoodBank(foodbanks.westside);
});

//makes "view details" button on page get information for that specific food banks once clicked
document.getElementById("viewCentral").addEventListener("click", function() {
    clickFoodBank(foodbanks.central);
});

document.getElementById("viewNorthside").addEventListener("click", function() {
    clickFoodBank(foodbanks.northside);
});

document.getElementById("viewWestside").addEventListener("click", function() {
    clickFoodBank(foodbanks.westside);
});
