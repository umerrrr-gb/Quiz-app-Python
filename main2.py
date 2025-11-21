if __name__ == "__main__":
  questions = [
      "What is the capital of Pakistan?",
      "What is the highest mountain in the world?",
      "What is the largest planet in our solar system?"
  ]
  answers = [
      "A. Islamabad \nB. Karachi \nC. Multan",
      "A. K2 \nB. Mount Everest \nC. Himalayas",
      "A. Jupiter \nB. Saturn \nC. Earth"
  ]

  CorrectAnswers = [0, 1, 0]
  PlayerScore = 0

  print("Welcome to this quiz app :)")

  for i in range(len(questions)):
      print("\nQuestion #", i + 1)
      print(questions[i])
      print(answers[i])

      # Taking input from the user
      userinput = input("Choose the correct Answer! (A/B/C): ").upper()

      if userinput == 'A' and CorrectAnswers[i] == 0:
          PlayerScore += 1
      elif userinput == 'B' and CorrectAnswers[i] == 1:
          PlayerScore += 1
      elif userinput == 'C' and CorrectAnswers[i] == 2:
          PlayerScore += 1

  print("\nQuiz is completed :)")
  print("Player score is {0}/{1}".format(PlayerScore, len(questions)))