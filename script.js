
 
document.addEventListener("DOMContentLoaded", function () {

    const quizForm = document.getElementById("quizForm");

    if (quizForm) {

        quizForm.addEventListener("submit", function (event) {

            let score = 0;

            const questions = ["q1", "q2", "q3"];

            for (let question of questions) {

                const selected = document.querySelector(
                    'input[name="' + question + '"]:checked'
                );

                if (!selected) {
                    return;
                }

                score += Number(selected.value);
            }

            document.getElementById("score").value = score;

        });

    }

});
