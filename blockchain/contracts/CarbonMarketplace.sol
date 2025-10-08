// pragma solidity ^0.8.20;

// contract CarbonMarketplace {

//     struct Listing {
//         address seller;
//         uint256 credits;
//         uint256 price; // price per credit in wei
//         bool active;
//     }

//     // State variable to store all listings
//     Listing[] public allListings;

//     /// @notice List carbon credits for sale
//     /// @param credits Number of credits to sell
//     /// @param price Price per credit in wei
//     /// @return listingId The index of the new listing
//     function listCredits(uint256 credits, uint256 price) public returns(uint256 listingId) {
//         allListings.push(Listing(msg.sender, credits, price, true));
//         return allListings.length - 1;
//     }

//     /// @notice Buy carbon credits from a listing
//     /// @param listingId The listing index
//     /// @param credits Number of credits to buy
//     function buy(uint256 listingId, uint256 credits) public payable {
//         Listing storage l = allListings[listingId];
//         require(l.active, "Listing inactive");
//         require(credits <= l.credits, "Not enough credits");

//         uint256 totalPrice = credits * l.price;
//         require(msg.value >= totalPrice, "Insufficient payment");

//         // Update listing
//         l.credits -= credits;
//         if (l.credits == 0) {
//             l.active = false;
//         }

//         // Transfer ETH to seller
//         payable(l.seller).transfer(totalPrice);
//     }

//     /// @notice Get details of a specific listing
//     /// @param id The listing index
//     /// @return seller Seller address
//     /// @return credits Number of credits left
//     /// @return price Price per credit
//     /// @return active Whether listing is active
//     function getListing(uint256 id) public view returns(address seller, uint256 credits, uint256 price, bool active){
//         Listing memory l = allListings[id];
//         return (l.seller, l.credits, l.price, l.active);
//     }

//     /// @notice Get total number of listings
//     /// @return count Number of listings
//     function getListingsCount() public view returns(uint256 count){
//         return allListings.length;
//     }
// }







// pragma solidity ^0.8.20;

// contract CarbonMarketplace {
//     address public admin;
//     mapping(address => uint256) public balances;

//     struct Listing {
//         address seller;
//         uint256 credits;
//         uint256 price; // price per credit in wei
//         bool active;
//     }

//     Listing[] public allListings;

//     constructor() {
//         admin = msg.sender;
//     }

//     modifier onlyAdmin() {
//         require(msg.sender == admin, "Not admin");
//         _;
//     }

//     /// @notice Admin issues credits to a user
//     function issueCredits(address user, uint256 amount) public onlyAdmin {
//         balances[user] += amount;
//     }

//     function listCredits(uint256 credits, uint256 price) public returns (uint256 listingId) {
//         require(balances[msg.sender] >= credits, "Not enough credits");
//         balances[msg.sender] -= credits;
//         allListings.push(Listing(msg.sender, credits, price, true));
//         return allListings.length - 1;
//     }

//     function buy(uint256 listingId, uint256 credits) public payable {
//         Listing storage l = allListings[listingId];
//         require(l.active, "Listing inactive");
//         require(credits <= l.credits, "Not enough credits");

//         uint256 totalPrice = credits * l.price;
//         require(msg.value >= totalPrice, "Insufficient payment");

//         // Update listing
//         l.credits -= credits;
//         if (l.credits == 0) {
//             l.active = false;
//         }

//         // Transfer credits to buyer
//         balances[msg.sender] += credits;

//         // Transfer ETH to seller
//         payable(l.seller).transfer(totalPrice);
//     }

//     function getListing(uint256 id) public view returns (address seller, uint256 credits, uint256 price, bool active) {
//         Listing memory l = allListings[id];
//         return (l.seller, l.credits, l.price, l.active);
//     }

//     function getListingsCount() public view returns (uint256 count) {
//         return allListings.length;
//     }
// }



// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract CarbonMarketplace {
    address public admin;
    mapping(address => uint256) public balances;

    struct Listing {
        address seller;
        uint256 credits;
        uint256 price; // price per credit in wei
        bool active;
    }

    Listing[] public allListings;

    constructor() {
        admin = msg.sender;
    }

    modifier onlyAdmin() {
        require(msg.sender == admin, "Not admin");
        _;
    }

    /// Admin mints new credits on-chain
    function issueCredits(address user, uint256 amount) external onlyAdmin {
        balances[user] += amount;
    }

    /// Transfer credits (must be called by 'from' wallet)
    function transferCredits(address from, address to, uint256 amount) external {
        require(msg.sender == from, "Not authorized");
        require(balances[from] >= amount, "Not enough credits");
        balances[from] -= amount;
        balances[to] += amount;
    }

    /// Seller lists credits for sale (credits are locked from seller balance)
    function listCredits(uint256 credits, uint256 price) public returns (uint256 listingId) {
        require(balances[msg.sender] >= credits, "Not enough credits");
        balances[msg.sender] -= credits;
        allListings.push(Listing(msg.sender, credits, price, true));
        return allListings.length - 1;
    }

    /// Buyer purchases credits from a listing by sending ETH = credits * price
    function buy(uint256 listingId, uint256 credits) public payable {
        Listing storage l = allListings[listingId];
        require(l.active, "Listing inactive");
        require(credits <= l.credits, "Not enough credits");

        uint256 totalPrice = credits * l.price;
        require(msg.value >= totalPrice, "Insufficient payment");

        // update listing
        l.credits -= credits;
        if (l.credits == 0) l.active = false;

        // transfer credits to buyer
        balances[msg.sender] += credits;

        // transfer ETH to seller
        payable(l.seller).transfer(totalPrice);
    }

    /// View helpers
    function getListing(uint256 id) public view returns (address seller, uint256 credits, uint256 price, bool active) {
        Listing memory l = allListings[id];
        return (l.seller, l.credits, l.price, l.active);
    }

    function getListingsCount() public view returns (uint256 count) {
        return allListings.length;
    }
}
