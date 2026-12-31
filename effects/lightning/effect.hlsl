// Lightning: a thin feeler looks for its way down, then the bolt is there at once, strikes again and again, and falls to pieces.

float Dice(float2 cell, float seed)
{
	uint x = uint(int(floor(cell.x + 0.5))), y = uint(int(floor(cell.y + 0.5))), s = uint(int(floor(seed + 0.5)));
	uint k = x * 1597334677u ^ y * 3812015801u ^ s * 2798796415u;
	k = (k ^ (k >> 15u)) * 2246822519u;
	k = (k ^ (k >> 13u)) * 3266489917u;
	return float((k ^ (k >> 16u)) & 65535u) / 65535.0;
}

// Straight pieces with hard corners between them, and no two pieces equally long. -0.5 to 0.5.
float Kinks(float x, float seed)
{
	float i = floor(x), one = i + 0.7 * Dice(float2(i, 1.0), seed);
	if (x < one)
	{
		i -= 1.0;
	}
	float from = i + 0.7 * Dice(float2(i, 1.0), seed), to = i + 1.0 + 0.7 * Dice(float2(i + 1.0, 1.0), seed);
	return lerp(Dice(float2(i, 2.0), seed), Dice(float2(i + 1.0, 2.0), seed), saturate((x - from) / (to - from))) - 0.5;
}

// How far aside the bolt runs at this height: large bends, smaller kinks on them, tiny ones on those.
float Way(float y, float seed, float mistake, float time)
{
	if (mistake > 0.5)
	{
		return 0.07 * sin(y * 9.0 + seed + time * 2.0) + 0.03 * sin(y * 21.0 - time * 3.0);
	}
	return 0.26 * Kinks(y * 4.0, seed) + 0.085 * Kinks(y * 13.0, seed + 11.0) + 0.028 * Kinks(y * 37.0, seed + 23.0);
}

// How far this place is from the bolt. A steep piece would come out thicker, so the slope is taken out.
float Away(float x, float y, float seed, float mistake, float time)
{
	float here = Way(y, seed, mistake, time), slope = (Way(y + 0.002, seed, mistake, time) - Way(y - 0.002, seed, mistake, time)) / 0.004;
	return abs(x - here) / sqrt(1.0 + slope * slope);
}

float4 Effect(float2 uv, float2 size, float time, float Thick, float Glow, float Branches, float Hue, float Mistake)
{
	float beat = frac(time / 2.4) * 2.4, storm = floor(time / 2.4);
	float x = (uv.x - 0.5) * size.x / size.y, y = uv.y / 0.86, pixel = 1.0 / size.y;
	float3 tint = lerp(float3(0.30, 0.45, 1.0), float3(1.0, 0.50, 0.08), Hue);
	float strikes = beat - 0.55, seed = storm * 97.0, there = 0.0, end = 1.0, thin = 1.0;
	if (Mistake > 0.5)
	{
		there = smoothstep(0.0, 0.3, beat) * smoothstep(2.3, 1.7, beat);
	}
	else if (strikes < 0.0)
	{
		// The feeler. Its large way stays, its tip glows, and it hurries as it comes near.
		end = pow(saturate(beat / 0.55), 1.6);
		there = 0.16 + 1.1 * exp(-max(end - y, 0.0) * 16.0);
		thin = 0.45;
	}
	else
	{
		// Ten times in a second another way. In between it nearly goes out.
		float n = floor(strikes * 10.0), part = frac(strikes * 10.0);
		seed += n * 13.0;
		there = (n < 0.5 ? 1.25 : 0.45 + 0.75 * Dice(float2(n, 5.0), seed)) * lerp(1.0, 0.25, part) * step(strikes, 0.7);
		// Dying it loses pieces. It does not fade as one long thread.
		there *= smoothstep(-0.10, 0.10, Dice(float2(floor(y * 13.0), n), seed + 3.0) - smoothstep(0.30, 0.75, strikes));
	}
	float wide = Mistake > 0.5 ? 0.020 : 0.0032 * Thick * thin, off = Away(x, y, seed, Mistake, time), shown = step(y, end) * smoothstep(1.03, 1.0, y);
	float core = smoothstep(wide + pixel, wide - pixel * 0.5, off) * there * shown;
	// The glow follows only the large bends, or it hangs on every small kink like a comb.
	float calm = Mistake > 0.5 ? off : abs(x - 0.26 * Kinks(y * 4.0, seed));
	float light = (exp(-off * 60.0 / Glow) * 0.7 + exp(-calm * 14.0 / Glow) * 0.35) * there * shown;
	// Side branches leave at a sharp angle, get thinner, and end in nothing.
	for (float k = 0.0; k < Branches - 0.5; k += 1.0)
	{
		if (Mistake < 0.5)
		{
			float from = 0.08 + 0.80 * (k + Dice(float2(k, 7.0), seed)) / max(Branches, 1.0), side = Dice(float2(k, 8.0), seed) < 0.5 ? -1.0 : 1.0;
			float long_ = 0.10 + 0.26 * Dice(float2(k, 9.0), seed), lean = 0.55 + 0.9 * Dice(float2(k, 10.0), seed), along = (y - from) / long_;
			if (along > 0.0 && along < 1.0 && y < end)
			{
				float own = Way(from, seed, 0.0, time) + side * lean * (y - from) + (0.11 * Kinks(y * 15.0, seed + k * 31.0) + 0.03 * Kinks(y * 41.0, seed + k * 17.0) - 0.11 * Kinks(from * 15.0, seed + k * 31.0) - 0.03 * Kinks(from * 41.0, seed + k * 17.0));
				float d = abs(x - own) / sqrt(1.0 + lean * lean), left = 1.0 - along, w = wide * (0.25 + 0.45 * left);
				core = max(core, smoothstep(w + pixel, w - pixel * 0.5, d) * there * left * 0.75);
				light += exp(-d * 40.0 / Glow) * there * left * 0.35;
			}
		}
	}
	// Where it strikes, the ground lights up for a moment.
	float2 foot = float2(x - Way(1.0, seed, Mistake, time), (y - 1.0) * 3.2);
	float flash = strikes > 0.0 && Mistake < 0.5 ? (exp(-dot(foot, foot) * 14.0) * 0.45 + exp(-dot(foot, foot) * 160.0)) * exp(-strikes * 6.0) : 0.0;
	return float4(float3(1.0, 0.97, 0.92) * core * 2.2 + tint * (light * 0.55 * Glow + flash * 0.8), saturate(core));
}
