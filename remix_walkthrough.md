# Remix VM walkthrough

1. Open https://remix.ethereum.org. In the File explorer, create Guestbook.sol and paste the skeleton.
2. Solidity compiler tab: choose a 0.8.24 (or newer 0.8.x) compiler and click Compile. Fix errors until it compiles.
3. Deploy & run tab: Environment = Remix VM (no wallet, no real money). Click Deploy.
4. Under "Deployed Contracts", expand Guestbook. Type a message next to `post` and click it.
5. Change ACCOUNT (the drop-down at the top of the Deploy tab) and post again; do this from 3 different accounts.
6. Click `count` and `getEntry` (index 0, 1, 2) to read them back. Try index 99: you should see your error message.
7. Try posting an empty message: the transaction must revert with your require message.
8. Gas: in the terminal at the bottom, click a transaction to expand it and read "gas" and "transaction cost".
   Calls to view functions show "call" and cost no gas when you call them directly.
9. Events: the expanded transaction shows "logs" with your MessagePosted event.

Screenshots for your README: the deployed contract with the 3 messages, one expanded transaction with gas and logs,
and the revert for the empty message.
