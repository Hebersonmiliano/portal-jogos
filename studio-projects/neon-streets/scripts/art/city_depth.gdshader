shader_type canvas_item;
render_mode unshaded;
uniform float sky_shift = 0.0;
uniform bool reduced = false;

void fragment() {
	vec2 uv = UV;
	vec4 base = texture(TEXTURE, uv);
	// Central opening only: exclude the foreground poles, fence and telephone booth.
	float xmask = smoothstep(0.392, 0.405, uv.x) * (1.0 - smoothstep(0.487, 0.498, uv.x));
	float ymask = 1.0 - smoothstep(0.19, 0.235, uv.y);
	vec2 shifted_uv = vec2(clamp(uv.x + sky_shift, 0.392, 0.505), uv.y);
	vec3 depth = mix(base.rgb, texture(TEXTURE, shifted_uv).rgb, xmask * ymask * 0.88);
	// Deliberate grade: reserve the brightest values for lamps/signs and actors.
	float road = smoothstep(0.63, 0.74, uv.y);
	vec3 grade = depth * mix(vec3(0.83, 0.86, 0.94), vec3(0.69, 0.74, 0.85), road);
	float luma = dot(depth, vec3(0.2126, 0.7152, 0.0722));
	grade = mix(grade, depth * 0.91, smoothstep(0.65, 0.95, luma) * 0.46);
	COLOR = vec4(mix(grade, depth * vec3(0.81, 0.86, 0.95), float(reduced)), base.a);
}
