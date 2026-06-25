const server_url = "http://localhost:3000/cards";

user_cards = document.querySelectorAll(".user_card .cards");
opponent_cards = document.querySelectorAll(".opponent_card .cards");

function shuffleCards(cards) {
    return [...cards].sort(() => Math.random() - 0.5);
}


async function assignCards() {
    try {
        const fetchCards = await fetch(server_url);
        const cardData = await fetchCards.json();
       
        const emperorSide = cardData.emperorSide;
        const slaveSide = cardData.slaveSide;


        
        let player1_cards;
        let player2_cards;

        if (Math.random() < 0.5){
            player1_cards = emperorSide;
            player2_cards = slaveSide;
        }
        else{
            player1_cards = slaveSide;
            player2_cards = emperorSide;
        }

        player1_cards = shuffleCards(player1_cards);
        player2_cards = shuffleCards(player2_cards);

        player1_cards.forEach((card, index) => {
            user_cards[index].innerHTML = `<img src = "${card.image}">`
        });

        player2_cards.forEach((card, index) => {
            opponent_cards[index].innerHTML = `<img src = "../Assets/Back_of_the_card.png">`
        });

        console.log(player1_cards);
        console.log(player2_cards);


    }
    catch (error){
        console.error("Error Fetching Cards: ", error);
    }
}

assignCards();