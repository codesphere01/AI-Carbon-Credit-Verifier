const hre = require("hardhat");

async function main() {
    // Replace with deployed contract address
    const contractAddress = require("./../frontend/contracts/CarbonMarketplace-address.json").address;

    const CarbonMarketplace = await hre.ethers.getContractFactory("CarbonMarketplace");
    const marketplace = await CarbonMarketplace.attach(contractAddress);

    const [seller, buyer] = await hre.ethers.getSigners();

    console.log("Seller address:", seller.address);
    console.log("Buyer address:", buyer.address);

    // Seller lists 50 credits at price 1000 wei per credit
    let tx = await marketplace.connect(seller).listCredits(50, 1000);
    await tx.wait();

    const listingId = (await marketplace.getListingsCount()) - 1;
    console.log("Listing created with ID:", listingId);

    // Buyer buys 10 credits
    tx = await marketplace.connect(buyer).buy(listingId, 10, { value: 10 * 1000 });
    await tx.wait();

    const listing = await marketplace.getListing(listingId);
    console.log("Listing after purchase:", listing);
}

main().catch((error) => {
    console.error(error);
    process.exitCode = 1;
});
