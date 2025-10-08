// SPDX-License-Identifier: MIT
pragma solidity >=0.5.0 <0.9.0;

contract MyContract {
    string private name;
    uint private age;

    constructor() {
        name = "khushi";
        age = 19;
    }

    function getName() public view returns (string memory) {
        return name;
    }

    function getAge() public view returns (uint) {
        return age;
    }
}
