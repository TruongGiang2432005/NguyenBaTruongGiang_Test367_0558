from flask import Flask, request, jsonify
from cipher.Playfair.playfair_cipher import PlayFairCipher
from cipher.Ecc.ecc_cipher import ECCCipher

app = Flask(__name__)

# ==================================================
# PLAYFAIR CIPHER
# ==================================================

@app.route('/api/playfair/encrypt', methods=['POST'])
def playfair_encrypt():
    data = request.json
    key = data.get('key')
    plaintext = data.get('message')
    
    cipher = PlayFairCipher(key)
    encrypted_message = cipher.encrypt(plaintext)
    
    return jsonify({
        'encrypted_message': encrypted_message
    })

@app.route('/api/playfair/decrypt', methods=['POST'])
def playfair_decrypt():
    data = request.json
    key = data.get('key')
    ciphertext = data.get('message')
    
    cipher = PlayFairCipher(key)
    decrypted_message = cipher.decrypt(ciphertext)
    
    return jsonify({
        'decrypted_message': decrypted_message
    })

# ==================================================
# ECC CIPHER
# ==================================================

ecc_cipher = ECCCipher()

@app.route('/api/ecc/generate_keys', methods=['GET'])
def ecc_generate_keys():
    ecc_cipher.generate_keys()
    
    return jsonify({
        'message': 'Keys generated successfully'
    })

@app.route('/api/ecc/sign', methods=['POST'])
def ecc_sign():
    data = request.json
    message = data.get('message')
    
    private_key, _ = ecc_cipher.load_keys()
    signature = ecc_cipher.sign(message, private_key)
    
    return jsonify({
        'signature': signature.hex()
    })

@app.route('/api/ecc/verify', methods=['POST'])
def ecc_verify():
    data = request.json
    message = data.get('message')
    signature_hex = data.get('signature')
    
    public_key, _ = ecc_cipher.load_keys()
    signature = bytes.fromhex(signature_hex)
    
    is_verified = ecc_cipher.verify(message, signature, public_key)
    
    return jsonify({
        'is_verified': is_verified
    })

# ==================================================
# MAIN
# ==================================================

if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )