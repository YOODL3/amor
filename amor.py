import time
import sys
import os

# Helper function for typing effect
def type_print(text, delay=0.05):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print()

def clear_screen():
    # FIXED: changed os.path.name to os.name
    os.system('cls' if os.name == 'nt' else 'clear')

def main():
    clear_screen()
    
    # 1. The "Engineer" Setup
    print("\033[92minitializing system kernel...\033[0m")
    time.sleep(1)
    print("[OK] CPU Check")
    time.sleep(0.4)
    print("[OK] Memory Integrity")
    time.sleep(0.4)
    print("[OK] Emotional Core Linked")
    time.sleep(1)
    
    # 2. The "Error"
    print("\n\033[91mWARNING: CRITICAL ERROR DETECTED\033[0m")
    time.sleep(0.5)
    print("Error Code: 0xL0V3")
    print("Description: Missing critical dependency '_MODULE'")
    time.sleep(1.5)
    
    print("\nSystem requires manual authorization to install patch.")
    print("User: WALTER | Status: WAITING FOR INPUT")
    print("-" * 40)
    
    # 3. Her Interaction
    # Using input() which works for Python 3
    input("\n>> Pressione ENTER para corrigir o erro...")
    
    # 4. The Proposal
    clear_screen()
    time.sleep(1)
    type_print("Analisando dados...", 0.1)
    time.sleep(1)
    type_print("Encontrada a solução perfeita.", 0.1)
    time.sleep(1)
    
    print("\n" + "="*40)
    print("       SOLICITAÇÃO DE SISTEMA")
    print("="*40 + "\n")
    
    type_print("Oi, meu amor. O sistema não funciona sem você.", 0.08)
    time.sleep(1)
    type_print("\nEu viajei o mundo para te encontrar.", 0.08)
    time.sleep(1)
    
    # The Big Question
    print("\n\033[1m\033[95m[ QUESTÃO CRÍTICA ]\033[0m")
    type_print("Você aceita ser a minha Valentine? (S/N)", 0.1)
    
    # .strip() removes whitespace, .upper() handles lowercase input
    response = input("\n>> ").strip().upper()

    # 5. Success
    if response in ['S', 'SIM', 'sim', 'YES']:
        print("\n\033[92mSUCCESS! DEPENDENCY INSTALLED.\033[0m")
        time.sleep(0.5)
        print("System Status: 100% HAPPY")
        print("Status: APAIXONADO (IN LOVE)")
        
        # Simple ASCII Heart
        print("""
          *** ** ***
        ** ** ** ** **
       ** * ** ** ** **
       ** ** AMOR ** **
        ** ** ** ** **
          ** ** ** *
            ** * **
              ***
               *
        """)
        input("\n(Pressione Enter para beijar o desenvolvedor)")
        
    else:
        # Just in case she jokes around
        print("\nError: Invalid Answer. Try again. I'm persistent!")

if __name__ == "__main__":
    main()