function serialize_json(a){
    if(!(a instanceof Object) && !(a instanceof Array)){
        return JSON.stringify(String(a));
    }
    var canonical_str = [];
    for (const [key, value] of Object.entries(a)) {
        if(!(value instanceof Array)){
            canonical_str.push(JSON.stringify(String(key)).toUpperCase());
            canonical_str.push(serialize_json(value));
        }else{
            canonical_str.push(JSON.stringify(String(key)).toUpperCase());
            for(index in value){
                canonical_str.push(JSON.stringify(String(key)).toUpperCase());
                canonical_str.push(serialize_json(value[index]));
            }
        }
    }

    return canonical_str.join('')
}

async function hash(string) {
    const utf8 = new TextEncoder().encode(string);
    const hashBuffer = await crypto.subtle.digest('SHA-256', utf8);
    const hashArray = Array.from(new Uint8Array(hashBuffer));
    const hashHex = hashArray.map((bytes) => bytes.toString(16).padStart(2, '0')).join('');
    return hashHex;
}

function hash(string) {
    const utf8 = new TextEncoder().encode(string);
    return crypto.subtle.digest('SHA-256', utf8).then((hashBuffer) => {
        const hashArray = Array.from(new Uint8Array(hashBuffer));
        const hashHex = hashArray.map((bytes) => bytes.toString(16).padStart(2, '0')).join('');
        return hashHex;
    });
}

var xp = JSON.parse(JSON.stringify(x["receipts"][0]));

var s = serialize_json(xp);

await hash(s)
sjcl.codec.hex.fromBits(sjcl.hash.sha256.hash(s));

