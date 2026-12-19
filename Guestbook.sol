// SPDX-License-Identifier: MIT
pragma solidity ^0.8.24;

/// @title Guestbook: anyone can post a short message.
/// Skeleton for the VirtualWorks Blockchain internship, Task 2. Fill in the TODOs.
contract Guestbook {
    struct Entry {
        address author;
        string message;
        uint256 timestamp;
    }

    Entry[] private entries;

    event MessagePosted(address indexed author, uint256 indexed index, string message, uint256 timestamp);

    function post(string calldata message) external {
        // TODO: reject an empty message with require(..., "Message is empty")
        // TODO: store an Entry with msg.sender, the message and block.timestamp
        // TODO: emit MessagePosted(...)
    }

    function count() external view returns (uint256) {
        // TODO
    }

    function getEntry(uint256 index) external view returns (address author, string memory message, uint256 timestamp) {
        // TODO: require the index to exist, with a clear error message, then return the fields
    }
}
