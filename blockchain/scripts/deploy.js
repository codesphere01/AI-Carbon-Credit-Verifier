// const hre = require("hardhat");
// const fs = require("fs");

// async function main() {
//   const CarbonMarketplace = await hre.ethers.getContractFactory("CarbonMarketplace");
//   const contract = await CarbonMarketplace.deploy();
//   await contract.deployed();
//   console.log("Deployed at:", contract.address);

//   const data = {
//     address: contract.address,
//     abi: JSON.parse(contract.interface.format('json'))
//   }

//   fs.mkdirSync("contractData", { recursive: true });
//   fs.writeFileSync("contractData/CarbonMarketplace.json", JSON.stringify(data, null, 2));
// }

// main().catch(err => {
//   console.error(err);
//   process.exit(1);
// });





// const hre = require("hardhat");

// async function main() {
//     const CarbonMarketplace = await hre.ethers.getContractFactory("CarbonMarketplace");
//     const marketplace = await CarbonMarketplace.deploy();
//     await marketplace.deployed();

//     console.log("CarbonMarketplace deployed to:", marketplace.address);

//     // Save ABI and address for backend
//     const fs = require("fs");
//     const contractsDir = __dirname + "/../frontend/contracts";
//     if (!fs.existsSync(contractsDir)) {
//         fs.mkdirSync(contractsDir, { recursive: true });
//     }

//     fs.writeFileSync(
//         contractsDir + "/CarbonMarketplace-address.json",
//         JSON.stringify({ address: marketplace.address }, undefined, 2)
//     );

//     const MarketplaceArtifact = artifacts.readArtifactSync("CarbonMarketplace");
//     fs.writeFileSync(
//         contractsDir + "/CarbonMarketplace.json",
//         JSON.stringify(MarketplaceArtifact, null, 2)
//     );
// }

// main().catch((error) => {
//     console.error(error);
//     process.exitCode = 1;
// });



const fs = require("fs");
const path = require("path");

async function main() {
  const [deployer] = await ethers.getSigners();

  console.log("Deploying contracts with account:", deployer.address);
  console.log("Account balance:", (await deployer.getBalance()).toString());

  const Factory = await ethers.getContractFactory("CarbonMarketplace");
  const contract = await Factory.deploy();
  await contract.deployed();

  console.log("CarbonMarketplace deployed to:", contract.address);

  const outDir = path.join(__dirname, "../../frontend/contracts");
  if (!fs.existsSync(outDir)) fs.mkdirSync(outDir, { recursive: true });

  fs.writeFileSync(path.join(outDir, "CarbonMarketplace-address.json"), JSON.stringify({ address: contract.address }, null, 2));

  const artifact = artifacts.readArtifactSync("CarbonMarketplace");
  fs.writeFileSync(path.join(outDir, "CarbonMarketplace.json"), JSON.stringify(artifact, null, 2));

  console.log("ABI + address saved to frontend/contracts/");
}

main()
  .then(()=>process.exit(0))
  .catch(e => { console.error(e); process.exit(1); });
