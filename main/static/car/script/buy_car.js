async function buyCar(carId) {
  if (!window.ethereum) {
    alert("Установи MetaMask");
    return;
  }

  try {
    const web3 = new Web3(window.ethereum);
    await window.ethereum.request({ method: "eth_requestAccounts" });

    const accounts = await web3.eth.getAccounts();
    const userWallet = accounts[0];

    const res = await fetch(`/car/order/${carId}/price/`);
    const data = await res.json();
    const ethPrice = data.eth_price;

    const valueInWei = web3.utils.toWei(ethPrice.toString(), "ether");
    const valueInHex = "0x" + BigInt(valueInWei).toString(16);

    const txHash = await window.ethereum.request({
      method: "eth_sendTransaction",
      params: [{
        from: userWallet,
        to: window.APP_CONFIG.receiverWallet,
        value: valueInHex,
      }]
    });

    alert("Транзакция отправлена. Пожалуйста, подождите подтверждения (не закрывайте страницу).");

    const confirmRes = await fetch(`/car/order/${carId}/confirm/`, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
        "X-CSRFToken": getCSRFToken()
      },
      body: JSON.stringify({ tx_hash: txHash })
    });

    const confirmData = await confirmRes.json();

    if (confirmRes.ok) {
      alert("Успешно! Машина куплена.");
      location.reload();
    } else {
      alert("Ошибка проверки: " + confirmData.error);
    }

  } catch (error) {
    console.error(error);
    alert("Ошибка: " + (error.message || "Транзакция отклонена"));
  }
}

function getCSRFToken() {
  return document.cookie.split('; ')
    .find(row => row.startsWith('csrftoken'))
    ?.split('=')[1];
}