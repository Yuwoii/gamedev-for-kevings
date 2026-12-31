// Soft clouds of chance: the base of dust, mist, fire and cracks.

// A number from 0 to 1 for each whole cell. Made from whole numbers, so every graphics card gives the same one.
float Dice(float2 cell, float seed)
{
	uint x = uint(int(floor(cell.x + 0.5))), y = uint(int(floor(cell.y + 0.5))), s = uint(int(floor(seed + 0.5)));
	uint k = x * 1597334677u ^ y * 3812015801u ^ s * 2798796415u;
	k = (k ^ (k >> 15u)) * 2246822519u;
	k = (k ^ (k >> 13u)) * 3266489917u;
	return float((k ^ (k >> 16u)) & 65535u) / 65535.0;
}

// The recipe that most tutorials use. `slip` stands for the tiny difference with which two neighbours work out the same corner.
float SineDice(float2 cell, float slip)
{
	return frac(sin(dot(cell, float2(127.1, 311.7))) * 43758.5453 + slip);
}

// Four corners of a cell, blended softly.
float Noise(float2 p, float seed, float mistake)
{
	float2 i = floor(p), f = frac(p);
	f = f * f * (3.0 - 2.0 * f);
	if (mistake > 0.5)
	{
		float slip = 0.35;
		return lerp(lerp(SineDice(i, 0.0), SineDice(i + float2(1.0, 0.0), slip), f.x), lerp(SineDice(i + float2(0.0, 1.0), slip), SineDice(i + float2(1.0, 1.0), slip), f.x), f.y);
	}
	return lerp(lerp(Dice(i, seed), Dice(i + float2(1.0, 0.0), seed), f.x), lerp(Dice(i + float2(0.0, 1.0), seed), Dice(i + float2(1.0, 1.0), seed), f.x), f.y);
}

float4 Effect(float2 uv, float2 size, float time, float Scale, float Layers, float Mistake)
{
	float2 p = float2(uv.x * size.x / size.y, uv.y) * Scale + float2(time * 0.25, 0.0);
	float sum = 0.0, weight = 0.5, all = 0.0;
	// Large lumps first, then finer ones on top. Each layer is half as strong as the last.
	for (float k = 0.0; k < Layers - 0.5; k += 1.0)
	{
		sum += weight * Noise(p, k, Mistake);
		all += weight;
		weight *= 0.5;
		p = p * 2.13 + 7.7;
	}
	float n = smoothstep(0.2, 0.8, sum / all);
	return float4(lerp(float3(0.06, 0.07, 0.10), float3(0.86, 0.82, 0.74), n), 1.0);
}
